'''
Given an array of meeting time interval objects consisting of start and end times [(start_1,end_1),(start_2,end_2),...] (start_i < end_i), find the minimum number of rooms required to schedule all meetings without any conflicts.

Note: (0,8),(8,10) is NOT considered a conflict at 8.

Example 1:

Input: intervals = [(0,40),(5,10),(15,20)]

Output: 2
Explanation:
room1: (0,40)
room2: (5,10),(15,20)

Example 2:

Input: intervals = [(4,9)]

Output: 1
'''

"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
# [ (5, 10), (15, 20), (0, 40) ]
# [ ]
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        # Sort meetings chronologically by start time
        intervals.sort(key=lambda x: x.start)

        # Min-heap storing only the end times of allocated rooms.
        # A 1-element list is already a valid heap, so no heapify() is needed.
        rooms: List[int] = [intervals[0].end]

        for interval in intervals[1:]:
            # If the earliest-ending room is free, reuse it with the new end time
            if rooms[0] <= interval.start:
                heapq.heapreplace(rooms, interval.end)
            # Otherwise, no room is free—allocate a new one
            else:
                heapq.heappush(rooms, interval.end)

        return len(rooms)