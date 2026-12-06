import re


#getting the english words
def load_words():
    with open('words_alpha.txt') as word_file:
        valid_words = set(word_file.read().split())
    return valid_words


# starting with the original decryption method and will edit for multiple shifts

class Rotating_CC:
    ALPHA_upper = ('A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z')
    ALPHA_lower = ('a', 'b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z')
    EnglishWords = load_words()
    
    def RCC_encrypt(self, msg, shift):
        return self.RCC(msg, shift)
    

    def RCC_decrypt(self, msg, shift=1):
        if shift > 26:
            return None
        new_msg = self.RCC(msg, -shift)
        if self.test_accuracy(new_msg) > .75:
            return new_msg
        return self.RCC_decrypt(msg, shift+1)
                
    #can be improved on in the future by selecting a max number of words to attempt a translation. Save time on longer documents            
    def test_accuracy(self, msg):
        msg = msg.lower()
        msg_words = re.findall(r'[a-zA-Z]+', msg)
        if len(msg_words) > 0:
            whole = len(msg_words)
        else:
            whole = 1
        part = 0
        for word in msg_words:
            if word in self.EnglishWords:
                part +=1
        return part/whole
        
      
    def RCC (self, msg, shiftList):
        new_msg = ""
        position = 0
        k = len(shiftList)
        
        for ch in msg:
            if ch in self.ALPHA_upper:
                new_shift = shiftList[position%k] *(position//k+1) 
                i = self.ALPHA_upper.index(ch)
                ch = self.ALPHA_upper[(i + new_shift)%26]
                position += 1

            elif ch in self.ALPHA_lower:
                new_shift = shiftList[position%k] *(position//k+1)
                i = self.ALPHA_lower.index(ch)
                ch = self.ALPHA_lower[(i + new_shift)%26]
                position +=1
            
            new_msg += ch
        return new_msg

