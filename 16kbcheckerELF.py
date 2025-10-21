import zipfile
import os
import struct

APK_PATH = "app-release.apk"  # change this to your APK path
EXTRACT_PATH = "extracted_libs"

def read_p_align(so_path):
    with open(so_path, 'rb') as f:
        data = f.read()

        # Cek magic ELF
        if data[:4] != b'\x7fELF':
            return None

        ei_class = data[4]  # 1 = 32-bit, 2 = 64-bit

        if ei_class == 2:  # ELF64
            e_phoff = struct.unpack_from('<Q', data, 32)[0]
            e_phentsize = struct.unpack_from('<H', data, 54)[0]
            e_phnum = struct.unpack_from('<H', data, 56)[0]
            for i in range(e_phnum):
                phoff = e_phoff + i * e_phentsize
                if phoff + 56 > len(data): continue
                p_type = struct.unpack_from('<I', data, phoff)[0]
                if p_type == 1:  # PT_LOAD
                    return struct.unpack_from('<Q', data, phoff + 48)[0]

        elif ei_class == 1:  # ELF32
            e_phoff = struct.unpack_from('<I', data, 28)[0]
            e_phentsize = struct.unpack_from('<H', data, 42)[0]
            e_phnum = struct.unpack_from('<H', data, 44)[0]
            for i in range(e_phnum):
                phoff = e_phoff + i * e_phentsize
                if phoff + 32 > len(data): continue
                p_type = struct.unpack_from('<I', data, phoff)[0]
                if p_type == 1:  # PT_LOAD
                    return struct.unpack_from('<I', data, phoff + 28)[0]

    return None


def main():
    os.makedirs(EXTRACT_PATH, exist_ok=True)

    with zipfile.ZipFile(APK_PATH, 'r') as apk:
        apk.extractall(EXTRACT_PATH)

    print("\n===== PAGE SIZE CHECK RESULTS =====")
    for root, _, files in os.walk(EXTRACT_PATH):
        for file in files:
            if file.endswith('.so'):
                so_path = os.path.join(root, file)
                arch = os.path.basename(root)
                p_align = read_p_align(so_path)
                if p_align is not None:
                    print(f"{file:30} | {arch:15} | {p_align} ({'16KB ✅' if p_align == 16384 else '4KB ⚠️'})")

if __name__ == "__main__":
    main()
