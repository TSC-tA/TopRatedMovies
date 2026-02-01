
# Movie Ratings Program
# Reads movies and their ratings from a file, updates lists, calculates

Movies = []
ratings = []
# Reading data from the file 
with open('NameMovie.txt', 'r') as file: 
    
    for line in file:
        parts = line.strip().split('=')
        Movies.append(parts[0])
        ratings.append(float(parts[1]))
        
        
# printing the first, middle, and last element in the list
print(ratings[0:7:3])
print(Movies[0:7:3]) 


# Update second element
Movies[1] = 'Forrest Gump'
ratings[1]= 2  
print(ratings)
print(Movies)

# Add new movies
Movies.append('Fight Club')
Movies.append('The Lord of the Rings') # adding two elements to the list
ratings.append(9.2)
ratings.append(2.9)
print(ratings)

# Create a sublist containing the last three ratings
Sublist = ratings[4:7:1] 
print(Sublist)


# Print movies with rating > 8 and calculate average rating 
total = 0
count = 0
for movie, rate in zip(Movies, ratings):
    
    if rate > 8:
        print('the movie is:')
        print(f'{movie} with rating {rate}')

    total += rate
    count +=1
    average = total / count
print(f'the average rating is : {average:.2f}')

