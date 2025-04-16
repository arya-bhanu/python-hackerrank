def mutate_string(string, position, character):
    lists = list(string)
    lists[position] = character
    return ''.join(lists)


str = input()
posChar = input().split()
