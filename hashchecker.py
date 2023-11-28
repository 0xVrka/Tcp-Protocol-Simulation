import hashlib

def calculate_hash(file_path):
    # Create a hash object
    hash_object = hashlib.sha256()

    # Open the file in binary mode and update the hash
    with open(file_path, 'rb') as file:
        while chunk := file.read(8192):
            hash_object.update(chunk)

    # Return the hexadecimal representation of the hash
    return hash_object.hexdigest()

def compare_hashes(file1_path, file2_path):
    # Calculate hashes for both files
    hash1 = calculate_hash(file1_path)
    print(hash1)
    hash2 = calculate_hash(file2_path)
    print(hash2)

    # Compare the hashes
    if hash1 == hash2:
        print("Hashes match! The files are identical.")
    else:
        print("Hashes do not match. The files are different.")

if __name__ == "__main__":
    # Replace 'file1.txt' and 'file2.txt' with your file paths
    file1_path = r'c:\Users\Haidar\Documents\Latihan coding\Tubes-Jarkom\tugas-besar-if3130-jaringan-komputer-jarkon\initest16.pdf'
    file2_path = r'c:\Users\Haidar\Documents\Latihan coding\Tubes-Jarkom\tugas-besar-if3130-jaringan-komputer-jarkon\testtest.pdf'

    compare_hashes(file1_path, file2_path)
