
from mrjob.job import MRJob
import csv

COL_DEPARTMENT = 3

class MREmployeeCountByDept(MRJob):

    def mapper(self, _, line):
        
        if line.startswith("Unnamed: 0"):
            return

        try:
            reader = csv.reader([line])
            tokens = next(reader)
            
            if len(tokens) > COL_DEPARTMENT:
                department = tokens[COL_DEPARTMENT].strip()
                if department:  
                    yield department, 1
            
        except Exception:
            self.increment_counter('Mapper', 'Malformed Lines', 1)

    def reducer(self, department, counts):
        """
        Suma los conteos (los '1's) para cada departamento.
        """
        yield department, sum(counts)

if __name__ == '__main__':
    instance = MREmployeeCountByDept()
    instance.run()

    
