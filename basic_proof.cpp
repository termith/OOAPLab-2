#include <string>

class Term {
public:
  virtual Term reduce();
};

class Var : public Term {
public:
  explicit Var(const std::string &name) noexcept : name_(name) {};

private:
  std::string name_;
};

class Zero : public Term {};

class Add : public Term {
public:
  Add(const Term &lhs, const Term &rhs) : lhs_(lhs), rhs_(rhs) {}
  Term reduce() {
    if (std::is_same<decltype(rhs_), Zero>::value) {
      return lhs_;
    } else if (std::is_same<decltype(lhs_), Zero>::value) {
      return rhs_;
    }
    return *this;
  };

private:
  Term rhs_;
  Term lhs_;
};

int main() {
  Var named_term = Var("name");
  Zero zero = Zero();
  // Тут применяется динамическое связывание
  // У named_term и zero вызовется метод reduce базового класса Term
  Add add_zero(named_term.reduce(), zero.reduce());
  // А здесь - Add
  add_zero.reduce();
  return 0;
}