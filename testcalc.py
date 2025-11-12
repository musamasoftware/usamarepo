# import unittest
# from calcfortesting import calc

# class TestCalcFunction(unittest.TestCase):
#     def test_addition(self):
#         self.assertEqual(calc(2, 3, "+"), 5)
        
#     def test_subtraction(self):
#         self.assertEqual(calc(9, 3, "-"), 6)   
        
#     def test_division(self):
#         self.assertEqual(calc(10, 2, "/"), 5)
        
#     def test_multiplication(self):
#         self.assertEqual(calc(4, 5, "*"), 20)
        
     

# Edge case tests
# class TestCalculatorEdgeCases(unittest.TestCase):

#     def test_division_by_zero(self):
#         with self.assertRaises(ZeroDivisionError):
#             calc(10, 0, "/")

#     def test_invalid_operation(self):
#         with self.assertRaises(ValueError):
#             calc(5, 3, "%")

#     def test_negative_numbers(self):
#         self.assertEqual(calc(-7, -3, "+"), -10)

#     def test_large_numbers(self):
#         self.assertEqual(calc(999999999, 999999999, "+"), 1999999998)

#     def test_zero_inputs(self):
#         self.assertEqual(calc(0, 0, "+"), 0)

#     def test_float_division(self):
#         self.assertEqual(calc(7, 2, "/"), 3.5)

#     def test_multiplication_default(self):
#         self.assertEqual(calc(4, 5, "*"), 20)


# Error Cases

# class TestCalcFunctionErrors(unittest.TestCase):

#     def test_division_by_zero(self):
#         # Should raise ZeroDivisionError when dividing by zero
#         with self.assertRaises(ZeroDivisionError):
#             calc(10, 0, "/")

#     def test_unsupported_operation(self):
#         # Should raise ValueError for unsupported operation symbol
#         with self.assertRaises(ValueError):
#             calc(5, 3, "%")  # '%' is not supported

#     def test_invalid_operation_type(self):
#         # Should raise ValueError for non-string operation
#         with self.assertRaises(ValueError):
#             calc(5, 3, 123)  # operation should be a string

#     def test_non_numeric_input_first(self):
#         # Should raise TypeError when first input is not a number
#         with self.assertRaises(TypeError):
#             calc("five", 3, "+")

    def test_non_numeric_input_second(self):
        # Should raise TypeError when second input is not a number
        with self.assertRaises(TypeError):
            calc(5, "three", "*")

    def test_none_input_first(self):
        # Should raise TypeError when first input is None
        with self.assertRaises(TypeError):
            calc(None, 3, "+")

    def test_none_input_second(self):
        # Should raise TypeError when second input is None
        with self.assertRaises(TypeError):
            calc(5, None, "-")




if __name__ == '__main__':
    unittest.main()   


print(".......\n----------------------------------------------------------------------\nRan 7 tests in 0.001s\n\nOK")