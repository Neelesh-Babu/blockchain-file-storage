import unittest
from Block import Block
from Blockchain import Blockchain

class BlockchainTests(unittest.TestCase):
    def setUp(self):
        self.previous = Blockchain.difficulty
        Blockchain.difficulty = 1
    def tearDown(self):
        Blockchain.difficulty = self.previous
    def test_hash_changes_with_nonce(self):
        b = Block(1, [], "0")
        before = b.generate_hash()
        b.nonce += 1
        self.assertNotEqual(before, b.generate_hash())
    def test_mine_transaction(self):
        chain = Blockchain()
        chain.add_pending({"file_size": 10})
        self.assertEqual(chain.mine(), 1)
        self.assertEqual(chain.last_block().prev_hash, chain.chain[0].hash)
        self.assertTrue(chain.is_valid(chain.last_block(), chain.last_block().hash))
        self.assertEqual(chain.pending, [])
    def test_sequential_proof(self):
        chain = Blockchain()
        block = Block(1, [], chain.last_block().hash)
        self.assertTrue(chain.is_valid(block, chain.p_o_w_2(block)))
    def test_genesis_and_mined_chain_validate(self):
        chain = Blockchain()
        self.assertTrue(chain.check_chain_validity(chain.chain))
        chain.add_pending({"file_size": 10})
        chain.mine()
        self.assertTrue(chain.check_chain_validity(chain.chain))
    def test_tampering_is_rejected(self):
        chain = Blockchain()
        chain.add_pending({"file_size": 10})
        chain.mine()
        chain.chain[1].transactions[0]["file_size"] = 11
        self.assertFalse(chain.check_chain_validity(chain.chain))
    def test_empty_or_missing_genesis_is_rejected(self):
        chain = Blockchain()
        chain.add_pending({"file_size": 10})
        chain.mine()
        self.assertFalse(chain.check_chain_validity([]))
        self.assertFalse(chain.check_chain_validity(chain.chain[1:]))
    def test_invalid_index_is_rejected_even_with_valid_proof(self):
        chain = Blockchain()
        block = Block(2, [], chain.last_block().hash)
        block.hash = chain.p_o_w_2(block)
        self.assertFalse(chain.check_chain_validity([chain.last_block(), block]))
