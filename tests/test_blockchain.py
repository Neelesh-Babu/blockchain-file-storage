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
