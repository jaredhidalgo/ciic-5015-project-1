:: Task 1
::python pacman.py -l tinyMaze -p SearchAgent -a fn=tinyMazeSearch

::python pacman.py -l tinyMaze -p SearchAgent 
::python pacman.py -l mediumMaze -p SearchAgent 
::python pacman.py -l bigMaze -z .5 -p SearchAgent

python autograder.py -q q1

:: Task 2
::python pacman.py -l mediumMaze -p SearchAgent -a fn=bfs 
::python pacman.py -l bigMaze -p SearchAgent -a fn=bfs -z .5

::python eightpuzzle.py

python autograder.py -q q2

:: Task 3
::python pacman.py -l mediumMaze -p SearchAgent -a fn=ucs 
::python pacman.py -l mediumDottedMaze -p StayEastSearchAgent 
::python pacman.py -l mediumScaryMaze -p StayWestSearchAgent

python autograder.py -q q3

:: Task 4
::python pacman.py -l bigMaze -z .5 -p SearchAgent -a fn=astar,heuristic=manhattanHeuristic

python autograder.py -q q4
