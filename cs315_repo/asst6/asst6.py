"""
devise a dynamic programming solution to the following problem: there is a string of
characters which might have been a sequence of words with all the spaces removed

Let the input string be x = x1x2...xn. We define the subproblem split(i) as that of determining
whether it is possible to correctly add spaces to xixi+1...xn. Let dict(w) be the function that will
look up a provided word in the dictionary, and return true iff the word w is in it

"""

"""
Dictionary Steps:
- store the dictionary as a set
- look through that set with dict(w)

dict(w):
- search through set to see if w is a word
- return boolean
    

split(i): recurrance relation

base case: if you reach past the end of the string

subproblems: solve for each index i from 0 to n
    - split(n)?         can last character be split
    - split(n-1)?       can n-1 onward be split
        ... 
    - split(1)
    - split(0)

    in other words:
    is split[0:i] in dict
        -if True, is split(n) also True

"""

def split_string(file):
    #read in input file

    with open(file, "r") as f:
        input_text = f.read().strip()

    #load dictionary
        
    dict_set = set()
    with open("diction10k.txt", 'r') as dict_file:
        for line in dict_file:
            dict_set.add(line.strip())

    #setup dict(w) function
            
    def dict(w):
        return w in dict_set

    #dp set-up
            
    n = len(input_text)
    #dp = True (means previous characters can be split)
    #create array where each idx holds if split is possible or not
    #from the beginning, all will hold False
    dp = [False] * (n + 1)
    #back[i] = j (means word from i to j is valid, next word starts at idx j)
    #fill an array with all -1
    back = [-1] * (n + 1)
    #base case: empty suffix (or after end of string) is splittable
    dp[n] = True

    #run dp+ backtracking

    #start from end of string and move backwards
    for i in range(n - 1, -1, -1):
        #try all possible end indx (j) for current word
        for j in range(i + 1, n + 1):
            #if i through j is a word and after j is splittable (true)
            if dict(input_text[i:j]) and dp[j]:
                #after i is splittable
                dp[i] = True
                #j is where next word starts
                back[i] = j
                #once valid split is found, don't need to try more j values
                break

    #print the split (if valid) or "not possible"
            
    #if string isn't splittable, then not possible
    if not dp[0]:
        print("Not possible")
    else:
        #use idx j(s) to save the split words
        result = []
        i = 0

        while i < n:
            #find idx of where next word start
            j = back[i]
            #extract and store the word
            result.append(input_text[i:j]) 
            #move to start of next word
            i = j
        #add word with spaces to result and print
        print(' '.join(result))

def main():
    filename = input("Enter the name of the input file: ").strip()
    try:
        split_string(filename)
    except FileNotFoundError:
        print(f"Error: file '{filename}' not found.")
    except Exception as e:
        print(f"An error occured with file {e}.")

if __name__ == '__main__':
    main()