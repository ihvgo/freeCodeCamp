def caesar(text, shift, encrypt = True): # Create a function that turns de cipher reusable to encrypt different messages
    # shift - Set the number that we're going to use to start the slicing of the alphabet
    # text - Is the message that the user want to encrypt
    if not isinstance(shift, int): # This verifies if the value os shift is an integer, if not, will return the message, otherwise will run normally
        return 'Shift must be and integer value.'
    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25' # That line checks if the shift value are greater or equal to 1 and if not exceed 25, the last index of our alphabet
    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = -shift # That will operate the opposite way, decrypting the input

    shifted_alphabet = alphabet[shift:] # Set the new start of the alphabet to 5 letters from the original beginning, but we need to include the first 5 letters again
    shifted_alphabet = alphabet[shift:] + alphabet[:shift] # Include again the first 5 letter of the alphabet, but instead of in the begging, include in the end

    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper()) # This will map each character of the first 
                                                                                                                #string with the corresponding character of the second string
                                                                  # and return a translation table with the Unicode ordinal of each character in the strings, 
                                                                  # with the .upper() method we're making the concatenation of the alphabet in lowercase and in uppercase
    return text.translate(translation_table) # This will generate the version of the string text translated with the method translate by using the translation table as argument

encrypted_text = caesar('freeCodeCamp', 3)

def encrypt(text, shift): # We'll use this for all the encryption processess 
    return caesar(text, shift)

def decrypt(text, shift): # And will use this for all the decryption processess, 
                          #this function work like this because we're passing the encrypt equal False, with this we can take the original value of the message
    return caesar(text, shift, encrypt = False)

encrypted_text = 'Pbhentr vf sbhaq va hayvxryl cynprf.' # This is a demo of how the decrypt work
decrypted_text = decrypt(encrypted_text, 13)
print(decrypted_text)

