from unittest import result


def amount_helper(nums_list, index, choices_made, cur_sum, target_sum, result):
    # Choice 1, found a valid combination
    if cur_sum == target_sum:
        result.append(list(choices_made))
        return

    # Choice 2, overshot. Stop exploring this track
    if cur_sum > target_sum:
        return

    # Check for duplicate numbers in list and iterate to next value
    for i in range(index, len(nums_list)):
        if nums_list[i] == nums_list[i-1] and i > index:
            continue

        choices_made.append(nums_list[i])
        amount_helper(nums_list, i + 1, choices_made, cur_sum + nums_list[i], target_sum, result) #fully explore after adding that number
        choices_made.pop() # then backtrack

def amount(nums_list, target_sum):
    result = []
    nums_list.sort() #makes sure we dont save duplicate solutions

    amount_helper(nums_list, 0, [], 0, target_sum, result)
    return result

# Test
print(amount([11,1,3,2,6,1,5], 8))