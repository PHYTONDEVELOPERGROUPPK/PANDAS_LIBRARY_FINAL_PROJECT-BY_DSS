#The Code
def _constructor(self):
        return StudentDataFrameimport pandas as pd
 
 
class StudentDataFrame(pd.DataFrame):
    """
    Our custom class that extends pandas DataFrame.
    Adds grade management methods for student data.
    Made by: M.Sami, M.Shziab, M.Dawood
    """
 
    # This is REQUIRED when subclassing DataFrame in pandas.
    # It tells pandas: when you do operations on this object,
    # return a StudentDataFrame — not a plain DataFrame.
    @property

 
    def add_grades(self):
        """
        New method: Adds a 'grade' column based on marks.
        Uses the inherited .apply() from NDFrame (parent class).
        """
        if 'marks' not in self.columns:
            raise ValueError("Need a 'marks' column!")
 
        def letter_grade(mark):
            if mark >= 85:  return 'A'
            elif mark >= 70: return 'B'
            elif mark >= 55: return 'C'
            elif mark >= 40: return 'D'
            else:            return 'F'
 
        # .apply() and .copy() are INHERITED from NDFrame
        result = self.copy()
        result['grade'] = result['marks'].apply(letter_grade)
        return result
 
    def class_stats(self):
        """
        New method: Returns a simple summary of class performance.
        """
