class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        oldcolor=image[sr][sc]
        if oldcolor==color:
            return image
        if sr>=0 and sc>=0 and sr<len(image) and sc<len(image[0]):
            image[sr][sc]=color

            if sr-1>=0 and image[sr-1][sc]==oldcolor:
                self.floodFill(image,sr-1,sc,color)
            
            if sr+1<len(image) and image[sr+1][sc]==oldcolor:
                self.floodFill(image,sr+1,sc,color)

            if sc-1>=0 and  image[sr][sc-1]==oldcolor:
                self.floodFill(image,sr,sc-1,color)

            if sc+1<len(image[0]) and image[sr][sc+1]==oldcolor:
                self.floodFill(image,sr,sc+1,color)
            
        return image
