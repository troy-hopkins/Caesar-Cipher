"""
Program which encrypts and decrypts messages where the use is in possession of the encryption key.
This is done using the Caesar cipher where each letter is "shifted" by a number along the alphabet.
The decryption process reverses these steps.

Program also contains a crack function. This tries every possible encryption key, and checks a dictionary wordlist
of common English words, the combination with the greatest number of dictionary words is returned to the user.

Author: T.C. Hopkins
Date: 09/06/2026
"""

#Encryption function, called when a user wishes to encrypt a message.
#Allows user input of both a message and a cryptographic key of an integer
#The function moves along the alphabet by the specified integer
#Returns each word as a python list
def encrypt(message, key):
    ciphertext = [] #Declares list to be appended
    for letter in message: #Each letter within the string is picked out
        if letter in alphabet: #Only alphabetical characters passed into algorithm
            index_pos = alphabet.index(letter) #Finds the index value of each letter in the string

            index_pos += key #Index position moved along by value of key
            if index_pos > 25: #For when the key moves past the boundary of alphabet
                index_pos -= 26 #For example 'ZZZ' with a key of 1 is accounted for
            elif index_pos < 0: #In case of user input negative number
                index_pos += 26
            encrypted_letter = alphabet[index_pos] #New index position is used to retrieve letter from alphabet
            ciphertext.append(encrypted_letter) #Each letter is appended to the list to be returned
        else:
            ciphertext.append(letter) #For any none dictionary characters, no processing, simply appended
    return ciphertext #Returns a list from the function

#Same as previous but reverses process by subtracting key instead of adding
#Some variable names remain the same as lots of variable names outside scope of functions limit my options
def decrypt(message, key): #Used to decrypt a message when a user possesses the appropriate key
    ciphertext = [] #Empty list to decrypt
    for letter in message: #Same as previous picks out each letter
        if letter in alphabet:
            index_pos = alphabet.index(letter)
            index_pos -= key #Main difference, reverses process from encryption
            if index_pos > 25:
                index_pos -= 26
            elif index_pos < 0:
                index_pos += 26
            encrypted_letter = alphabet[index_pos]
            ciphertext.append(encrypted_letter)
        else:
            ciphertext.append(letter)
    return ciphertext #Returns list

def force(message, key): #Used to decrypt a message when a user possesses the appropriate key
    ciphertext = [] #Empty list to decrypt
    for letter in message: #Same as previous picks out each letter
        if letter in alphabet:
            index_pos = alphabet.index(letter)
            index_pos += key #Main difference
            if index_pos > 25:
                index_pos -= 26
            elif index_pos < 0:
                index_pos += 26
            encrypted_letter = alphabet[index_pos]
            ciphertext.append(encrypted_letter)
        else:
            ciphertext.append(letter)
    return ciphertext #Returns list


def search_file(file_path, search_term):
    try:
        with open(file_path, "r") as file:
            for line_number, line in enumerate(file, start=1):
                if search_term.lower() in line.lower():
                    return True
        return False
    except FileNotFoundError:
        print(f"File {file_path} not found. Crack feature currently unavailable.")
        return False

#Creates a list of alphabetic characters all in uppercase, used for both algorithms
alphabet = ("A", "B", "C", "D", "E",
            "F", "G", "H", "I", "J", "K", "L", "M",
            "N", "O", "P", "Q", "R", "S", "T", "U",
            "V", "W", "X", "Y", "Z")

print("Welcome to Caesar Cipher program") #Simple home screen
instruction: int = 0
while instruction != 4: #Until option 4 is selected program repeats
    print("Please choose an option:")
    try:
        instruction = int(input("1. Encrypt\n2. Decrypt\n3. Crack\n4. Quit\n"))#Prompts user for integer to choose option

    except ValueError:

        print("Please enter a number!")
        continue
    #Encryption block
    if instruction == 1:
        plaintext = str(input("Please enter a message to encrypt:"))
        plaintext = plaintext.upper() #User inputs a string, all made uppercase for indexing list
        plaintext = plaintext.split() #List created with each word treated as separate object

        try:
            encryption_key = int(input("Please enter your encryption key (numeric):")) #Prompts user for integer
        except ValueError:
            print("Not a valid number, returning to menu.")
            continue
        except KeyboardInterrupt:
            print("\nInput cancelled.")
            break

        encryption_key %= 26 #Modularly dividing accounts for numbers larger than 26, as they only loop round anyway

        encrypted_message = [] #Empty list for appending

        for word in plaintext: #Each word in the list passed as a parameter individually
            encrypted_word = encrypt(word, encryption_key) #Accepts value of message end encryption key
            encrypted_word = "".join(encrypted_word) #Joins each character passed back as a list into a word as a string
            encrypted_message.append(encrypted_word) #Then appended to full message

        print ("The encrypted message is:") #Some formatting, prints each word from list as a sentence
        for item in encrypted_message:
            print(item, end=" ")
        print("") #Blank line before returning to menu loop

    #Decryption block. just refer to encryption block, only difference is inside the decrypt() function
    elif instruction == 2: #When user inputs 2
        encrypted_text = str(input("Please enter a message to decrypt:"))
        encrypted_text = encrypted_text.upper()
        encrypted_text = encrypted_text.split()

        try:
            encryption_key = int(input("Please enter your encryption key (numeric):")) #Prompts user for integer
        except ValueError:
            print("Not a valid number, returning to menu.")
            continue
        except KeyboardInterrupt:
            print("\nInput cancelled.")
            break

        encryption_key %= 26

        decrypted_message = []

        for word in encrypted_text:
            decrypted_word = decrypt(word, encryption_key)
            decrypted_word = "".join(decrypted_word)
            decrypted_message.append(decrypted_word)

        print("The decrypted message is:")
        for item in decrypted_message:
            print(item, end=" ")
        print("")

    #Crack block
    elif instruction == 3:
            encrypted_text = str(input("Please enter a message to crack:"))
            encrypted_text = encrypted_text.upper()
            encrypted_text = encrypted_text.split() #Splits each word into different list element
            potential_messages = {} #Empty dictionary for later use

            #Key loop
            for encryption_key in range(1,26): #Tries every possible combination - one at a time
                #Resets these for every key loop
                encrypted_message = []
                force_score = 0

                #Word loop
                for element in encrypted_text:
                    letters = list(element) #Splits to letters, passes to function for every letter
                    potential_letters = force(letters, encryption_key)
                    potential_word = "".join(potential_letters) #Recreates new word
                    encrypted_message.append(potential_word) #Appends to list until every word is encrypted/decrypted

                #Search for word loop
                for item in encrypted_message: #Checks each word in list against a wordlist
                    if search_file("words_alpha.txt", item):
                        force_score += 1 #Incremented by one for every word found
                potential_messages[force_score] = encrypted_message #Key assigned to each list as a value
                #If two messages have the same value it is overwritten
                #It is unlikely the correct message would have the same value as incorrect so this is irrelevant


            dictionary_keys = list(potential_messages.keys()) #Creates a list of all the dictionary keys
            largest_key = max(dictionary_keys) #Uses max function to find the largest key
            most_likely = potential_messages[largest_key] #Most likely found by retrieving the value using the largest key

            print("The cracked message is:")  # Some formatting, prints each word from list as a sentence
            for item in most_likely:
                print(item, end=" ")
            print("")  # Blank line before returning to menu loop
print("End of program")























