class Consensus:
    def __init__(self, blockchain, network):
        self.blockchain = blockchain
        self.network = network
    
    def resolve_conflicts(self):
        """
        Consensus algorithm: longest chain wins
        """
        max_length = len(self.blockchain.chain)
        new_chain = None
        
        # Query all peers for their chains
        for peer_host, peer_port in self.network.peers:
            try:
                # In a real implementation, you would request the chain from peers
                # For simplicity, we'll simulate this
                pass
            except:
                continue
        
        if new_chain:
            # Replace our chain if we found a longer valid chain
            self.blockchain.chain = new_chain
            return True
        
        return False
    
    def validate_block(self, block):
        """
        Validate a new block
        """
        # Check if block hash is valid
        if block.hash != block.calculate_hash():
            return False
        
        # Check if block is mined properly
        if block.hash[:self.blockchain.difficulty] != "0" * self.blockchain.difficulty:
            return False
        
        # Check if previous hash matches
        latest_block = self.blockchain.get_latest_block()
        if block.previous_hash != latest_block.hash:
            return False
        
        return True