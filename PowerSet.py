def powerset_helper(pointer, input, result, choices_made):
    # basecase, we've reached the end of the input
    if pointer == len(input):
        result.append(list(choices_made))
        return

    # Choice 1, we add the value at index to choices made
    choices_made.append(input[pointer])
    powerset_helper(pointer + 1, input, result, choices_made)

    # Choice 2, we exclude the value at index from choices made
    choices_made.pop() # undo the choice just made
    powerset_helper(pointer + 1, input, result, choices_made)

def powerset(input):
    choices_made = []
    result = []
    powerset_helper(0, input, result, choices_made)
    return result