import unittest
from unittest.mock import patch, MagicMock
from io import StringIO

from main import Calculator, CalculatorUI  # Import actual classes from rule-based code


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5, -3)
        self.assertEqual(result, -8)
        self.assertEqual(self.calculator.getResult(), -8)

    def test_add_mixed_numbers(self):
        result = self.calculator.add(5, -3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_add_zero(self):
        result = self.calculator.add(5, 0)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5, -3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_subtract_mixed_numbers(self):
        result = self.calculator.subtract(5, -3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_zero(self):
        result = self.calculator.subtract(5, 0)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5, 3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5, -3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_mixed_numbers(self):
        result = self.calculator.multiply(5, -3)
        self.assertEqual(result, -15)
        self.assertEqual(self.calculator.getResult(), -15)

    def test_multiply_zero(self):
        result = self.calculator.multiply(5, 0)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(15, 3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-15, -3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_mixed_numbers(self):
        result = self.calculator.divide(15, -3)
        self.assertEqual(result, -5)
        self.assertEqual(self.calculator.getResult(), -5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_initial_result_value(self):
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_initial_result_value_non_zero(self):
        calculator = Calculator(10.0)
        self.assertEqual(calculator.getResult(), 10.0)
        
    def test_float_division(self):
        result = self.calculator.divide(10, 4)
        self.assertEqual(result, 2.5)
        self.assertEqual(self.calculator.getResult(), 2.5)


class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.ui = CalculatorUI()

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_ui_addition(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("5.0 + 3.0 = 8.0")

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])
    @patch('builtins.print')
    def test_ui_subtraction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("5.0 - 3.0 = 2.0")

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    @patch('builtins.print')
    def test_ui_multiplication(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("5.0 * 3.0 = 15.0")

    @patch('builtins.input', side_effect=['4', '6', '3', '6'])
    @patch('builtins.print')
    def test_ui_division(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("6.0 / 3.0 = 2.0")

    @patch('builtins.input', side_effect=['4', '6', '0', '6'])
    @patch('builtins.print')
    def test_ui_division_by_zero(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Error: Cannot divide by zero")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_ui_clear(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Calculator cleared!")

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_ui_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Invalid choice! Please enter 1-6.")

    @patch('builtins.input', side_effect=['1', 'a', '5', '3', '6'])
    @patch('builtins.print')
    def test_ui_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Please enter a valid number!")
        mock_print.assert_any_call("5.0 + 3.0 = 8.0")

    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    @patch('builtins.print')
    def test_ui_keyboard_interrupt(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("\nGoodbye!")

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_ui_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")
    
    @patch('builtins.input', side_effect=['1', '5.5', '2.2', '6'])
    @patch('builtins.print')
    def test_ui_addition_float(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("5.5 + 2.2 = 7.7")

    @patch('builtins.input', side_effect=['1', '-5', '-3', '6'])
    @patch('builtins.print')
    def test_ui_addition_negative(self, mock_print, mock_input):
         self.ui.start()
         mock_print.assert_any_call("-5.0 + -3.0 = -8.0")

if __name__ == '__main__':
    unittest.main()