'''
This file indicates how nodes have to communicate, connect and talk to each other.
Protocol for messaging and syncing the blockchain and ledger, voting
Headers are sync, vote and check
sync: when a node demands to sync itself from targeted node (request to dump the ledger)
vote: when node demands from all nodes to vote on if a tx is legit or not (has phases 1:init of tx(doesnt exist),
                        2:confirmation(exists and ok),3:conflict(when tx is counterfeited))
'''