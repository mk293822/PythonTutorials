# ============================================
# SET METHODS 🔘
# ============================================

nums = {1, 2, 3}

nums.add(4)          # add item
nums.remove(2)       # remove item

nums2 = {3, 4, 5}

print(nums.union(nums2))        # {1,2,3,4,5}
print(nums.intersection(nums2)) # {3,4}
print(nums.difference(nums2))   # {1}