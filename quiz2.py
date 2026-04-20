def tallyscores():
    with open("records.txt", 'r') as f:
        for line in f:
            parts = line.split()
            name = parts[0]
            scores = parts[1:]
            total = 0
            for score in scores:
                total += int(score)
            avg = total / len(scores)
            print(name + ": " + " ".join(scores))
            print("average = " + str(avg))

tallyscores()
