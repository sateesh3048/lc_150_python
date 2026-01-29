def compare_list(act_list, exp_list):
    if act_list == exp_list:
        print(f"Success: {act_list}")
    else:
        print(f"Failure: actual: {act_list}, exp: {exp_list}")

def compare(act, exp):
    if act == exp:
        print(f"Success: {act}")
    else:
        print(f"Failure: actual: {act}, exp: {exp}")