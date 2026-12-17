import sys


class AusVoting:
    def __init__(self, candidates, names, ballots):
        self.candidates = candidates
        self.names = [*names]
        self.votes = {}
        self.percentage = {}
        self.ballots = [*ballots]
        self.eliminated = []
        self.checked_column_no = 0

        self.create_vote_table()
        self.count_vote()
        self.count_percentage()
        # self.elimination()
        # self.update_vote_table()
        self.check_winner()

    def create_vote_table(self):
        for i in self.names:
            self.votes.update({i:0})

    def count_vote(self):
        for i in self.ballots:
            candidate = self.names[i[0] - 1]
            # vote = self.votes[candidate]
            self.votes[candidate] += 1

    def count_percentage(self):
        total_votes = len(self.ballots)
        for key in self.votes.keys():
            if key not in self.eliminated:
                self.percentage.update({key: int(self.votes.get(key)/total_votes * 100)})

    def winner(self):
        for key, value in self.percentage.items():
            if value >= 50:
                return key
        return None

    def check_winner(self):
        # print(self.percentage)
        while True:
            if self.winner():
                print(self.winner())
                break
            else:
                self.update_vote_table()

    def elimination(self):
        lowest = self.percentage.get(self.names[0])
        eliminate_candidate = ""
        for key, value in self.percentage.items():
            if value < lowest:
                lowest = value
                eliminate_candidate = key

        self.percentage.pop(eliminate_candidate)
        self.votes.pop(eliminate_candidate)
        self.eliminated.append(eliminate_candidate)

        return eliminate_candidate, self.names.index(eliminate_candidate)

    def update_vote_table(self):
        eliminated, index = self.elimination()
        new_votes = [b[self.checked_column_no + 1] for b in self.ballots if b[self.checked_column_no] == index+1]
        self.checked_column_no += 1
        for i in new_votes:
            self.votes[self.names[i - 1]] += 1

        self.count_percentage()
        # print("New Votes:", self.votes,"\n", self.percentage)


    def __str__(self):
        return ("Votes: {} \nPercentage: {} \nBallots: {}".
                format(self.votes, self.percentage, self.ballots))

election = int(input())
candidates = int(input())
names = [input().strip() for i in range(candidates)]

lines = [line.strip() for line in sys.stdin if line.strip()]
ballots = [tuple(map(int, i.split())) for i in lines]

# e = AusVoting(candidates, names, ballots)

for i in range(election):
    AusVoting(candidates, names, ballots)
# print(election)












