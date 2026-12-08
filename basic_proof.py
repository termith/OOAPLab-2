from enum import Enum


class ProofContext: ...


class Tactic(Enum):
    rfl = "rfl"


# Наследование.
# Базовый класс тёрма, от которого наследуются переменные, числа и выражения
class Term: ...


class Var(Term):

    def __init__(self, name: str) -> None:
        super().__init__()
        self.name = name


class Zero(Term):

    def __eq__(self, value: object) -> bool:
        return isinstance(value, Zero)


class Add(Term):

    def __init__(self, lhs: Term, rhs: Term) -> None:
        super().__init__()
        self.lhs = lhs
        self.rhs = rhs


class ProofStep:

    def __init__(self, terms: list[Term], tactic: Tactic = Tactic.rfl) -> None:
        self.__tactic = tactic
        self.__terms = terms

    def apply(self, _: ProofContext) -> bool:
        # Полиморфизм
        # Шаг доказательства работает с разными тёрмами, и вызывает соответствующий метод ==
        result = True
        match self.__tactic:
            case Tactic.rfl:
                for t in self.__terms:
                    result = result and (t == self.__terms[0])
        return result


class Proof:

    PROOF_OK = 0  # доказательство валидно
    PROOF_ERR = 1  # в доказательстве есть ошибка
    PROOF_NIL = 3  # доказательство не валидировалось

    # Композиция
    # Класс доказательства содержит в себе экземпляры шагов и контекста
    def __init__(self, steps: list[ProofStep], ctx: ProofContext) -> None:
        self.__steps = list(steps)
        self.__ctx = ctx
        self.__proof_status = self.PROOF_NIL

    def validate(self) -> None:
        for step in self.__steps:
            if not step.apply(self.__ctx):
                self.__proof_status = self.PROOF_ERR
                break
        else:
            self.__proof_status = self.PROOF_OK
        return

    def get_proof_status(self):
        return self.__proof_status


if __name__ == "__main__":
    proof = Proof([ProofStep([Zero(), Zero()], Tactic.rfl)], ProofContext())
    assert proof.get_proof_status() == proof.PROOF_NIL
    proof.validate()
    assert proof.get_proof_status() == proof.PROOF_OK
    
    proof = Proof([ProofStep([Zero(), Term()], Tactic.rfl)], ProofContext())
    assert proof.get_proof_status() == proof.PROOF_NIL
    proof.validate()
    assert proof.get_proof_status() == proof.PROOF_ERR