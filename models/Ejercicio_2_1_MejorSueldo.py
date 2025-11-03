
from mrjob.job import MRJob
from mrjob.step import MRStep
import csv

COL_JOB_TITLE = 4
COL_SALARY = 11 

class MRBestJobBySalary(MRJob):

    def steps(self):

        return [
            MRStep(mapper=self.mapper_get_job_salary,
                   reducer=self.reducer_calc_avg_salary),
            MRStep(reducer=self.reducer_find_max_avg_salary)
        ]

    def mapper_get_job_salary(self, _, line):

        if line.startswith("Unnamed: 0"):
            return

        try:
            reader = csv.reader([line])
            tokens = next(reader)

            if len(tokens) > COL_SALARY:
                job_title = tokens[COL_JOB_TITLE].strip()
                salary_str = tokens[COL_SALARY].strip()

                if job_title and salary_str:
                    try:
                        salary = float(salary_str)
                        yield job_title, salary
                    except ValueError:
                        self.increment_counter('Mapper', 'Invalid Salary Format', 1)
        except Exception:
            self.increment_counter('Mapper', 'Malformed Lines', 1)

    def reducer_calc_avg_salary(self, job_title, salaries):

        total_salary = 0
        num_employees = 0

        for s in salaries:
            total_salary += s
            num_employees += 1

        if num_employees > 0:
            avg_salary = total_salary / num_employees

            yield None, (avg_salary, job_title)


    def reducer_find_max_avg_salary(self, _, avg_salary_pairs):

        try:
            max_pair = max(avg_salary_pairs)
            yield "Puesto con mejor sueldo promedio", max_pair
        except Exception:
            self.increment_counter('Reducer 2', 'Error finding max', 1)


# Punto de entrada
if __name__ == '__main__':
    instance = MRBestJobBySalary
    instance.run()
