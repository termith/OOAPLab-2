from random import randint
from typing import Sequence, Callable


class Job:
    def __init__(self) -> None:
        self.id_: int = randint(1, 100)

    def run(self) -> None:
        raise NotImplementedError


class IOBoundJob(Job):

    def __init__(self, data: str, logger: Callable[[IOBoundJob], None]) -> None:
        super().__init__()
        self.__logger = logger
        self.__data = data

    def run(self) -> None:
        print(f"Runing IO-bound operation with {self.__data}")


class CPUBoundJob(Job):

    def __init__(self, logger: Callable[[CPUBoundJob], None]) -> None:
        super().__init__()

    def run(self) -> None:
        print("Running CPU bound job")


class Processor:

    def process(self, jobs: Sequence[Job]) -> None:
        for job in jobs:
            job.run()


if __name__ == "__main__":

    def generic_logger(j: Job) -> None:
        print(f"Executing generic job with id: {j.id_}")

    def io_logger(j: IOBoundJob) -> None:
        print(f"Executing IO bound job with id {j.id_}")

    processor: Processor = Processor()
    # Контраваринтность: несмотря на то что конструктор IOBoundJob принимает логгер с IOBoundJob в качестве аргумента,
    # мы можем использовать более широкий тип generic_logger
    io_jobs: Sequence[IOBoundJob] = [
        IOBoundJob("test1", generic_logger),
        IOBoundJob("test2", io_logger),
    ]

    cpu_jobs: Sequence[CPUBoundJob] = [
        CPUBoundJob(generic_logger),
    ]
    # Ковариантность: вместо Sequence[Job] мы можем использовать
    # Sequence[IOJob]
    processor.process(io_jobs)
    # или Sequence[CPUJob]
    processor.process(cpu_jobs)
