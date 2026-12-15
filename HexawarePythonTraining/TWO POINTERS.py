def find_pair(scores, target):
    left = 0
    right = len(scores) - 1

    while left < right:
        total = scores[left] + scores[right]
        if total == target:
            return scores[left], scores[right]
        elif total < target:
            left += 1
        else:
            right -= 1

    return None