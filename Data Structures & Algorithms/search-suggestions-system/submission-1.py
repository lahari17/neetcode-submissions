class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:

        products.sort()

        result = []
        prefix = ""
        left = 0

        for char in searchWord:
            prefix+= char
            
            right = len(products)

            while left<right:
                mid = (left+right)//2

                if products[mid] < prefix:
                    left = mid + 1
                else:
                    right = mid

            suggestions = []

            for i in range(left, min(left+3, len(products))):
                if products[i].startswith(prefix):
                    suggestions.append(products[i])
                else:
                    break
            result.append(suggestions)
        return result