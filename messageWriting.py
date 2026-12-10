import os
from kRCC import Rotating_CC
from random import randint
    
class Message:
    
    def __init__(self):
        self.cipher = Rotating_CC()
        
        
    def get_chat_name(self):
        self.user = input("Username: ")
        recipient = input("Chat with: ")
        chat_name = [self.user, recipient]
        chat_name.sort()
        
        home = os.path.expanduser("~")
        chat_folder = os.path.join(home, "Documents", "USAO-Enigma-Messenger-Repo")
        os.makedirs(chat_folder, exist_ok=True)
        chat_file = os.path.join(chat_folder,  f"{chat_name[0]}-{chat_name[1]}.txt")
        
        return chat_file
        
    
    def write_msg(self):
        chat_file  = self.get_chat_name()
        
        if os.path.exists(chat_file):
            chat_history = self.read_msg(chat_file)
            print(chat_history)
        else:
            chat_history = ""
        
        msg = input("Message: ")
        
        if chat_history:
            chat_history = chat_history + f"\n[{self.user}]: {msg}"
        else:
            chat_history = f"[{self.user}]: {msg}"
        
        with open(chat_file, "w") as file:
            shiftList = [randint(1,25) for _ in range(5)] #change value of k here
            updated_chat = self.cipher.RCC_encrypt(chat_history, shiftList)
            file.write(updated_chat)
            
            
            
    def read_msg(self, chat_file): #add a pulling of the cipher names)
        if os.path.exists(chat_file):
            with open(chat_file, "r") as file:
                encrypted = file.read()
                decrypted = self.cipher.decrypt(encrypted, self.user, self.get_AKA(chat_file))
                return decrypted
        else:
            print("No chat history found.")
            return ''

    def get_AKA(self, chat_file): #edit to get both AKAs so we can compare in case the user isn't the first message?
        if os.path.exists(chat_file):
            with open(chat_file, "r") as file:
                encrypted = file.read()
        else:
            return None
        start = encrypted.index("[") +1
        end = encrypted.index("]")
        AKA = encrypted[start:end]
        return AKA