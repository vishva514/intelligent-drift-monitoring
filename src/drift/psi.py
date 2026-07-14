import numpy as np


class PSI:

    def calculate(self, reference, current, bins=10):

        reference = reference.dropna()
        current = current.dropna()

        breakpoints = np.linspace(0, 100, bins + 1)
        breakpoints = np.percentile(reference, breakpoints)

        reference_counts = np.histogram(reference, bins=breakpoints)[0]
        current_counts = np.histogram(current, bins=breakpoints)[0]

        reference_perc = reference_counts / len(reference)
        current_perc = current_counts / len(current)

        reference_perc = np.where(reference_perc == 0, 0.0001, reference_perc)
        current_perc = np.where(current_perc == 0, 0.0001, current_perc)

        psi = np.sum(
            (reference_perc - current_perc)
            * np.log(reference_perc / current_perc)
        )

        return round(float(psi), 4)