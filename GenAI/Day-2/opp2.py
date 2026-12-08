class Dataset:
    def __init__(self, data):
        self.data = data 

    def get_valid_data(self):
        result = []

        for i in self.data:
            if isinstance(i, (int, float)) and i >= 0:
                result.append(i)
        return result

    def average(self):
        valid_data = self.get_valid_data()
        if not valid_data:
            return 0  # Avoids ZeroDivisionError when there is no valid data

        total = 0
        count = 0
        for i in valid_data:
            count += 1
            total += i
        return total / count


class ScaledDataset(Dataset):
    def __init__(self,data,s):
        super().__init__(data)
        scale_data = data*s

    def get_valid_data(self):
        return super().get_valid_data()


d = ScaledDataset([10, -5, None, 20, 30], 3)

print(d.get_valid_data())
print(d.average())


d.add(40)

print(d.get_valid_data())
print(d.average())