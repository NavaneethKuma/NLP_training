word_counts = {"apple":5,"banana":2,"cherry":7}
vocabulary = 10
total = sum(word_counts.values())
def caluclate_laplace(word):
    count = word_counts.get(word,0)
    probability = (count+1)/(total+vocabulary)
    return probability
new_word = 'cherry'
result = caluclate_laplace(new_word)
print(result)