# project_pagerank
Using PageRank to determine "the most important character" in Game of Thrones  

# Note on database  
In the code, I practically removed the columns for book and type, because book is always 1 and type is always directed.  
If data were to change, updates must be made  

# Using PageRank to determine the most important character  
1) Treat each character like a "site"  
2) Each column is a speaker. Each row is a target. This means every column is normalized within itself, that is:  
        if A talks to B 2 times, C 5 times, and D 1 time, the column would look like this (weight/totalweight)  
            A  
        A  [0]  
        B  [2/8]  
        C  [5/8]  
        D  [1/8]  
    I chose this because I wanted to make the transition matrix like "If this guy's talking, where/who are we going to end up reading about?"  
    NOTE: Because every link is undirected, a target is also a source of the same weight  
3) In case of Spider Traps (same group of characters talking only between each other... somehow) and Dead Ends (characters that get mentioned but don't mention others), we'll use taxation  
    Although, from what it looks like, Dead Ends shouldn't be a consideration because all links are undirected
    But there are Spider Traps indeed!  
4) For the taxation step, my arbitrary choice of beta and number of steps are stored as constants    
