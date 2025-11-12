class ComputeStatistics:
    def __init__(self, file):
        self.file = file
        self.data = self._read_int()

    def _read_int(self):
        data = []
        try:
            with open(self.file, 'r') as f:
                for line in f:
                    data.append(int(line.strip()))
        except Exception as e:
            print(e)
        return data

    def count(self):
        return len(self.data)

    def summation(self):
        return sum(self.data)

    def average(self):
        return sum(self.data) / len(self.data) if self.data else 0

    def minimum(self):
        return min(self.data)

    def maximum(self):
        return max(self.data)


if __name__ == "__main__":
    file = "random_nums.txt"
    cs = ComputeStatistics(file)
    print("The values are:", cs.data)
    print("Total values in file are:", cs.count())
    print("Summation of data is:", cs.summation())
    print("Average of data is:", cs.average())
    print("Minimum value from data is:", cs.minimum())
    print("Maximum value from data is:", cs.maximum())

#Legacy Code 
# def compute_stats(file):
#     total = 0
#     sum_ = 0
#     min_ = None
#     max_ = None

#     try:
#         with open(file, 'r') as f:
#             for line in f:
#                 num = int(line.strip())
#                 total += 1
#                 sum_ += num

#                 if min_ is None or num < min_:
#                     min_ = num
#                 if max_ is None or num > max_:
#                     max_ = num

#         if total > 0:
#             average = round(sum_ / total)
#             print("total =", total)
#             print("summation =", sum_)
#             print("average =", average)
#             print("Minimum =", min_)
#             print("Maximum =", max_)
#         else:
#             print("The file is empty.")

#     except Exception as e:
#         print("Error reading file:", e)


# if __name__ == "__main__":
#     compute_stats("random_nums.txt")