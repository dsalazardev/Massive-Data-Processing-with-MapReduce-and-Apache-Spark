
from mrjob.job import MRJob
import csv

COL_DEPARTMENT = 3
COL_EXPERIENCE = 8

class MRAvgExperienceByDept(MRJob):

    def mapper(self, _, line):

        if line.startswith("Unnamed: 0"):
            return

        try:

            reader = csv.reader([line])
            tokens = next(reader)

            if len(tokens) > COL_EXPERIENCE:
                department = tokens[COL_DEPARTMENT].strip()

                experience_str = tokens[COL_EXPERIENCE].strip()

                if department and experience_str:
                    try:
                        experience = float(experience_str)
                        yield department, experience
                    except ValueError:
                        self.increment_counter('Mapper', 'Invalid Experience Format', 1)

        except Exception:
            self.increment_counter('Mapper', 'Malformed Lines', 1)

    def reducer(self, department, experience_list):

        total_experience = 0
        num_employees = 0

        for exp in experience_list:
            total_experience += exp
            num_employees += 1

        if num_employees > 0:
            avg_experience = total_experience / num_employees
            yield department, avg_experience

if __name__ == '__main__':
    instance = MRAvgExperienceByDept
    instance.run()
