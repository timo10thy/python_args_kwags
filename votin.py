candidates = {}
voters = set()
def register_candidates(*args, **kwargs):
	for candidate in args:
		if candidate.lower() not in candidates:
			candidates[candidate.lower()] = {"votes": 0}
	
	for candidate, details in kwargs.items():
		if candidate.lower() not in candidates:
			candidates[candidate.lower()] = {"votes": 0}
		candidates[candidate.lower()].update(details)
	return "Candidates registered successfully."
def cast_vote(voter_id, candidate):
	if voter_id in voters:
		return "You have already voted!"
	
	candidate_key = candidate.lower()
	if candidate_key not in candidates:
		return "Candidate not found!"
	
	candidates[candidate_key]["votes"] += 1
	voters.add(voter_id)
	return f"Vote casted for {candidate}."
def election_result():
	if not candidates:
		return "No candidates registered!"
	max_votes = max(c["votes"] for c in candidates.values())
	winners = [name for name, c in candidates.items() if c["votes"] == max_votes]
	return {"winners": winners, "candidates": candidates}
print(register_candidates("Alice", "Bob", Charlie={"party": "Green", "region": "North"}))
print(register_candidates(David={"party": "Blue", "region": "East"}))

print("--- Candidates Registered ---")
print(candidates)

print("\n--- Voting ---")
print(cast_vote("voter1", "Alice"))
print(cast_vote("voter2", "Bob"))
print(cast_vote("voter3", "Charlie"))
print(cast_vote("voter4", "Alice"))
print(cast_vote("voter1", "Bob"))  
print(cast_vote("voter5", "Eve")) 

print("\n--- Election Result ---")
print(election_result())

