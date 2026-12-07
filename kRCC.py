import re


#getting the english words
def load_words():
    with open('words_alpha.txt') as word_file:
        valid_words = set(word_file.read().split())
    return valid_words


# I ended up making two classes. One for encryption and one for decryption
class Rotating_CC_Encryption:
    ALPHA_upper = ('A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z')
    ALPHA_lower = ('a', 'b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z')
    EnglishWords = load_words()
    
    def RCC_encrypt(self, msg, shift):
        return self.RCC(msg, shift)
                
    #Removed the test accuracy. Unneccessary in new decryption method
    
      
    def RCC (self, msg, shiftList): 
        new_msg = ""
        position = 0
        k = len(shiftList)
        
        for ch in msg:
            
            if ch in self.ALPHA_upper:
                #new shift takes where we are in the list of shifts and multiplies it by how many times we have rotated through the list of shifts
                new_shift = shiftList[position%k] *(position//k+1)
                #find index of original character
                i = self.ALPHA_upper.index(ch)
                #new character is now that number plus new shift.
                ch = self.ALPHA_upper[(i + new_shift)%26]
                position += 1

            elif ch in self.ALPHA_lower:
                new_shift = shiftList[position%k] *(position//k+1)
                i = self.ALPHA_lower.index(ch)
                ch = self.ALPHA_lower[(i + new_shift)%26]
                position +=1
            
            new_msg += ch
        return new_msg



class Rotating_CC_Decryption:
    ALPHA_upper = ('A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z')
    ALPHA_lower = ('a', 'b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z')
    
    
    def recover_shifts(self, user, AKA):
        
        #this is looking character by character in the user name and in the encrypted name and finding the shift
        if user in self.ALPHA_upper:
            ai = self.ALPHA_upper.index(user)
            bi = self.ALPHA_upper.index(AKA)
            return (bi - ai) % 26

        if user in self.ALPHA_lower:
            ai = self.ALPHA_lower.index(user)
            bi = self.ALPHA_lower.index(AKA)
            return(bi - ai) % 26

        return None


    def get_observations(self, original, cipher, start_pos):
        observations = []
        position = start_pos
    
    #this gathers information (index of letter in the string not counting special characters and the shift)
        for a, b in zip(original, cipher):
            shift = self.recover_shifts(a,b)
            
            if shift is not None:
                observations.append((position, shift))
                position += 1
            
        return observations
    
    
    def find_key(self, observations, max_len=20):
        
        #try this for increasing lengths of shift list, starting at a length of one 
        for k in range(1, max_len + 1):
            key = {}
            valid = True

            for position, shift in observations:
                # multiplier is how many times we have looped through the list of shifts
                multiplier = (position // k) + 1
                #the shifts repeat like 1*(list), 2*(list), 3*(list), where the increasing number is the multiplier. This means the shift has to be divisible by the multiplier
                #ex: the shift is 3. First time around, shift 3. Second, shift 6. Third, shift 9. 9%3, 6%2, 3%1. 
                if shift % multiplier != 0:
                    valid = False
                    break
            
                base_shift = shift // multiplier
                index = position % k
                
                #check if we have already filled that index in our list of shifts. If we have, does it match?
                if index in key:
                    if key[index] != base_shift:
                        valid = False
                        break
                else:
                    key[index] = base_shift

            if valid and len(key) == k:
                return [key[i] for i in range(k)]
        return None