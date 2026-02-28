# Start of "Bad Code" - DO NOT CHANGE THIS SECTION EXCEPT FOR COPYING

def calculating_complex_value(num1, num2, is_addition_mode):
    # Check if addition mode is active
    first_num = num1 * 2 + 5
    second_num = num2 / 3 - 2
    if is_addition_mode == True:
        result = first_num + second_num
    else:
        result = first_num - second_num
    return result
    
# Making result decision on its own function
def result_decision(result):
    if result > 100:
        print("Big result!")
    elif result < 0:
        print("Negative result!")
    else:
        pass 
    return result
# Main part
first_num = 25
second_num = 15
activate_feature = True

result_decision(calculating_complex_value(first_num, second_num, activate_feature))
final_output = result_decision(calculating_complex_value(first_num, second_num, activate_feature))
print("The outcome is:", final_output)

# End of "Bad Code"
