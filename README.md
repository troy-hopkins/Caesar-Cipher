First attempt applying Cyber Specific concepts to my python code.
Studying for my PCEP exam in a few weeks, so this is just practice.
Program is fairly simple, explained in the doc strings.
Has a rudimentary menu system, functions to encrypt and decrypt a string using the Caesar Cipher which moves a designated number of steps along the alphabet.
Number of steps could be considered a Symmetric encryption key.

To decrypt an encrypted string user must posess both the Ciphertext as well as an appropriate key.
Crack function tries every possible key combination and references a dicitonary list to check how many occurences of Enlgish words exist.
The most sentence with the most number of valid words is returned to the user.

Naturally the Crack function needs this secondary file in order to function.

Program also features some basic exception handling, first time applying that also.

Thank you for taking the time to read <3
