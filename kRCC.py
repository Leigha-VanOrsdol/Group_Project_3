import re


#getting the english words
def load_words():
    with open('words_alpha.txt') as word_file:
        valid_words = set(word_file.read().split())
    return valid_words


# I ended up making two classes. One for encryption and one for decryption
class Rotating_CC:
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
              
                new_shift = (shiftList[position%k] *(position//k+1))
                #find index of original character
                i = self.ALPHA_upper.index(ch)
                #new character is now that number plus new shift.
                ch = self.ALPHA_upper[(i + new_shift)%26]
                position += 1

            elif ch in self.ALPHA_lower:
                new_shift = (shiftList[position%k] *(position//k+1))
                i = self.ALPHA_lower.index(ch)
                ch = self.ALPHA_lower[(i + new_shift)%26]
                position +=1
            
            new_msg += ch
        return new_msg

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
    
    
    def possible_shifts(self, observedShift, multiplier):
        possibleShifts = []
        
        for shift in range(26):
            if (shift*multiplier) %26 == observedShift:
                possibleShifts.append(shift)
                
        return possibleShifts
    
    
    def seperate_shiftSets(self, shiftSets):
        possibleSets = []
        
        def backtrack(i, cur):
            if i == len(shiftSets):
                possibleSets.append(cur[:])
                return
            
            for shift in shiftSets[i]:
                cur.append(shift)
                backtrack(i+1, cur)
                cur.pop()
        backtrack(0,[])
        return possibleSets


    def get_observations(self, original, cipher, start_pos = 0): #original will have to be the name of the user. Cipher will be pulled directly from msg.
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
                potentialShifts = self.possible_shifts(shift, multiplier)
                #the shifts repeat like 1*(list), 2*(list), 3*(list), where the increasing number is the multiplier. This means the shift has to be divisible by the multiplier
                #ex: the shift is 3. First time around, shift 3. Second, shift 6. Third, shift 9. 9%3, 6%2, 3%1.
                
                index = position % k
                
                #check if we have already filled that index in our list of shifts. If we have, does it match?
                if index not in key:
                    key[index] = set(potentialShifts)
                else:
                    key[index] &= set(potentialShifts) #syntax means the intersection. if we see the same key index later, we keep the value present in both observations
                    if len(key[index]) == 0: 
                        valid = False
                        break
                 
            if valid and len(key) == k:
                shiftSets = []
                for i in range(k):
                    if len(key[i]) ==0:
                        valid = False
                        break
                    shiftSets.append(key[i])
                    
                if valid:
                    return self.seperate_shiftSets(shiftSets)
        return None
    
    
    def decrypt(self, msg, user, AKA):
        observations = self.get_observations(user, AKA)
        shiftList = self.find_key(observations)
        if shiftList is None:
            return None
        
        topScore = -1
        topMsg = None
        
        for shiftSet in shiftList:
            shiftList_neg = list(map(lambda x: x*-1, shiftSet))
            new_msg = self.RCC(msg, shiftList_neg)
            score = self.test_accuracy(new_msg)
            if score > topScore:
                topScore = score
                topMsg = new_msg
        return topMsg
    
    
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
        
        