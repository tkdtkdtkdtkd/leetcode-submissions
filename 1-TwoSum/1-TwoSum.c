// Last updated: 12/25/2026, 4:19:52 PM
#include <stdio.h>
#include <stdlib.h>

int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    // Dynamically allocate memory for the return array
    int* result = (int*)malloc(2 * sizeof(int));
    if (result == NULL) {
        printf("Memory allocation failed\n");
        exit(1);
    }

    for (int i = 0; i < numsSize - 1; i++) {
        for (int j = i + 1; j < numsSize; j++) {
            if (nums[i] + nums[j] == target) {
                // Store the indices in the result array
                result[0] = i;
                result[1] = j;
                *returnSize = 2; // Set the return size to 2
                return result; // Return the array containing indices
            }
        }
    }

    // If no such pair is found, return NULL
    free(result); // Free allocated memory before returning NULL
    return NULL;
}