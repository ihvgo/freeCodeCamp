full_dot = '●'
empty_dot = '○'

def create_character(character_name, strength, intelligence, charisma):
    # Validation of name
    if not isinstance(character_name, str):
        return "The character name should be a string"
    
    if len(character_name) > 10:
        return "The character name is too long"
    
    if ' ' in character_name:
        return "The character name should not contain spaces"

    # Validation of stats
    stats = [strength, intelligence, charisma]
    
    # Verifies each stat individually
    for i, stat in enumerate(stats):
        if not isinstance(stat, int):
            return "All stats should be integers"
    
    for stat in stats:
        if stat < 1:
            return "All stats should be no less than 1"
    
    for stat in stats:
        if stat > 4:
            return "All stats should be no more than 4"
    
    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points"

    # Build of character string
    result = character_name
    result += f"\nSTR {full_dot * strength}{empty_dot * (10 - strength)}"
    result += f"\nINT {full_dot * intelligence}{empty_dot * (10 - intelligence)}" 
    result += f"\nCHA {full_dot * charisma}{empty_dot * (10 - charisma)}"
    
    return result

result = create_character('Yozo', 3, 2, 2)
print(result)


# full_dot = '●'
# empty_dot = '○'

# def create_character(character_name, strength, intelligence, charisma):
    
#     # Name Validation
#     if not isinstance(character_name, str):
#         return 'The character name should be a string.'
    
#     if len(character_name) > 10:
#         return 'The character name is too long.'
    
#     if ' ' in character_name:
#         return 'The character name should not contain spaces.'
    
#     # Stats Validation
#     stats = [strength, intelligence, charisma]
    
#     # Verifies if all stats are integers
#     if not all(isinstance(stat, int) for stat in stats):
#         return 'All stats should be integers.'
    
#     # Verifies if any are less than 1
#     if any(stat < 1 for stat in stats):
#         return 'All stats should be no less than 1.'
    
#     # Verifies if any are higher than 4
#     if any(stat > 4 for stat in stats):
#         return 'All stats should be no more than 4.'
    
#     # Verifies if the sum are more than 7
#     if sum(stats) != 7:
#         return 'The character should start with 7 points.'
    
#     # Build the character string
#     character_string = character_name
#     stat_names = ['STR', 'INT', 'CHA']
#     stat_values = [strength, intelligence, charisma]
    
#     for i in range(3):
#         stat_name = stat_names[i]
#         stat_value = stat_values[i]
#         character_string += f'\n{stat_name} {full_dot * stat_value}{empty_dot * (10 - stat_value)}'
    
#     return character_string

# # Test
# result = create_character("ren", 4, 2, 1)
# print(result)