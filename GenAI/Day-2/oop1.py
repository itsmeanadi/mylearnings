class Dataset:
    def __init__(self,data):
        self.data = data

    def size(self):
        return len(self.data)

    def get_valid_data(self):
        result = []

        for i in self.data:
            if isinstance(i, (int, float)) and i >= 0:
                result.append(i)

        return result

    def add(self,value):
        self.data.append(value)

    def average(self):
        valid_data = self.get_valid_data()
        av=0
        sum=0
        count=0
        for i in valid_data:
                count = count+1
                sum += i
        return (sum/count)

d1 = Dataset([10, -5, None, 20, 30])
d2 = Dataset([None, -5, 12 ,15, 20 ,"hello"])

print(d1.average()) 
print(d2.average())


# d1 = Dataset([10, -5, None, 20, "hello", 30])
# d2 = Dataset([5, 15])

# print(d1.size())
# print(d1.get_valid_data())

# d1.add(40)

# print(d1.get_valid_data())
# print(d2.size())


    