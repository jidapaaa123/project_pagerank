# project_pagerank
Using PageRank to determine "the most important character" in Game of Thrones  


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