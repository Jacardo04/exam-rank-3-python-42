def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    # creat a for loop that goes through the rows in matrix
    for row in matrix:
        # reverse the rows using built in reverse function
        row.reverse()
    # return matrix now reversed
    return matrix

if __name__ == "__main__":
    print(mirror_matrix([[-1, -2], [-3, -4]]))