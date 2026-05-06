lista = [-30,1223,-321,42323,323,-4]

def kadane(nums):
    max_global = max_atual = nums[0]

    for i in range(1, len(nums)):
        max_atual = max(nums[i], max_atual + nums[i])
        if max_atual > max_global:
            max_global = max_atual

    return max_global
print(kadane(lista))