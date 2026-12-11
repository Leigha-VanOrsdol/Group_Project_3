import time
from typing import Callable
from kRCC import Rotating_CC 

def time_encrypt(alg: Callable, text: str, shifts: tuple, repeats=3):
    #Return minimum encryption runtime over a few repeats
    best = float("inf")
    for _ in range(repeats):
        t0 = time.perf_counter()
        out = alg(text, shifts)
        dt = time.perf_counter() - t0
        best = min(best, dt)
    return best

def time_decrypt(rcc_obj: Rotating_CC, encrypted_msg: str, known_original: str, known_encrypted: str, repeats=3):
    #Return minimum decryption runtime
    best = float("inf")
    for _ in range(repeats):
        t0 = time.perf_counter()
        decrypted_msg = rcc_obj.decrypt(encrypted_msg, known_original, known_encrypted)
        dt = time.perf_counter() - t0
        best = min(best, dt)
    return best

if __name__ == "__main__":
    #Initialize the single Rotating_CC class
    rcc = Rotating_CC()
    
    text = "Testing the runtime of Cc-Leigha k-Rotating Caesar Cipher."
    all_shifts = (3, 5, 7, 11, 13, 17, 19)
    
    print("Original text: ", text)
    print("\nRuntime Results")
    print("-" * 72)
    print(f"{'k':<4} | {'Shifts':<24} | {'Encryption (s)':<16} | {'Decryption (s)':<16}")
    print("-" * 72)

    #Loops 6 times to see runtime results of different k
    for i in range(6):
        current_shifts = all_shifts[:i + 2]
        
        #Encryption runtime
        encryption_time = time_encrypt(rcc.RCC_encrypt, text, current_shifts)
        encrypted = rcc.RCC_encrypt(text, current_shifts)
        
        #Decryption runtime
        decryption_time = time_decrypt(rcc, encrypted, text, encrypted)
        
        print(f"{len(current_shifts):<4} | {str(current_shifts):<24} | {encryption_time:<16.10f} | {decryption_time:<16.10f}")