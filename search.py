# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util
from game import Directions
from typing import List

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()




def tinyMazeSearch(problem: SearchProblem) -> List[Directions]:
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState()) --> (5, 5)
    print("Is the start a goal?", problem.isGoalState(problem.getStartState())) --> bool
    print("Start's successors:", problem.getSuccessors(problem.getStartState())) --> ((5, 4), 'South', 1), ((4, 5), 'West', 1)]
    """
    stack_dfs = util.Stack()
    stack_dfs.push((problem.getStartState(), []))
    visited = set()
    while not stack_dfs.isEmpty():
        state_curr, path_full = stack_dfs.pop()
        if state_curr not in visited:
            visited.add(state_curr)
            if problem.isGoalState(state_curr):
                return path_full
            for successor, direction, _ in problem.getSuccessors(state_curr):
                if successor not in visited:
                    stack_dfs.push((successor, path_full + [direction]))
    return []

def breadthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """Search the shallowest nodes in the search tree first."""
    queue_bfs = util.Queue()
    queue_bfs.push((problem.getStartState(), [], 0))
    visited = set()
    while not queue_bfs.isEmpty():
        state_curr, path_full, total_cost = queue_bfs.pop()
        if state_curr not in visited:
            visited.add(state_curr)
            if problem.isGoalState(state_curr):
                return path_full
            for successor, direction, cost_step in problem.getSuccessors(state_curr):
                if successor not in visited:
                    queue_bfs.push((successor, path_full + [direction], total_cost + cost_step))
    return []

def uniformCostSearch(problem: SearchProblem) -> List[Directions]:
    """Search the node of least total cost first."""
    pq_ucs = util.PriorityQueue()
    pq_ucs.push((problem.getStartState(), [], 0), 0)
    visited = set()
    while not pq_ucs.isEmpty():
        state_curr, path_full, cost_total = pq_ucs.pop()
        if state_curr not in visited or problem.getCostOfActions(path_full) > cost_total:
            visited.add(state_curr)
            if problem.isGoalState(state_curr):
                return path_full
            for successor, direction, cost_step in problem.getSuccessors(state_curr):
                new_cost = cost_total + cost_step
                pq_ucs.push((successor, path_full + [direction], new_cost), new_cost)
    return []

def nullHeuristic(state, problem=None) -> float:
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic) -> List[Directions]:
    """Search the node that has the lowest combined cost and heuristic first."""
    pq_as = util.PriorityQueue()
    pq_as.push( (problem.getStartState(), [], 0), heuristic(problem.getStartState(), problem) )
    best_cost = {}
    while not pq_as.isEmpty():
        state_curr, path_full, cost_total = pq_as.pop()
        if state_curr not in best_cost.keys() or best_cost[state_curr] > cost_total:
            best_cost[state_curr] = cost_total
            if problem.isGoalState(state_curr):
                return path_full
            for successor, direction, cost_step in problem.getSuccessors(state_curr):
                new_cost = cost_total + cost_step
                priority = new_cost + heuristic(successor, problem)
                pq_as.push((successor, path_full + [direction], new_cost), priority)
    return []

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
