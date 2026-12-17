import unittest
from addition import a,b
   Class TestAddition(unittest.TestClass):
      def test_sum(self):
         self.assertEquals(a+b,30)

if __name__ == "__Main__":
unittest.main() 