class RegressionGate:

    def __init__(self, minimum_accuracy=80):
        self.minimum_accuracy = minimum_accuracy

    def evaluate(self, accuracy):

        passed = accuracy >= self.minimum_accuracy

        result = {
            "accuracy": accuracy,
            "minimum_accuracy": self.minimum_accuracy,
            "status": "PASS" if passed else "FAIL",
            "message": (
                "Agent performance is acceptable."
                if passed
                else "Agent performance dropped below the threshold!"
            )
        }

        return result