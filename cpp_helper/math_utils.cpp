#include <iostream>
#include <vector>

bool is_prime(int n) {
    if (n <= 1) return false;
    if (n == 2) return true;
    if (n % 2 == 0) return false;
    for (int i = 3; i * i <= n; i += 2) {
        if (n % i == 0) return false;
    }
    return true;
}

std::vector<int> get_factors(int n) {
    std::vector<int> factors;
    if (n <= 0) return factors;
    for (int i = 1; i <= n; ++i) {
        if (n % i == 0) {
            factors.push_back(i);
        }
    }
    return factors;
}

int calc_gcd(int a, int b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}

int calc_lcm(int a, int b) {
    if (a == 0 || b == 0) return 0;
    int g = calc_gcd(a, b);
    return (a / g) * b;
}

std::vector<int> make_arithmetic_sequence(int start, int step, int count) {
    std::vector<int> seq;
    if (count <= 0) return seq;
    for (int i = 0; i < count; ++i) {
        seq.push_back(start + step * i);
    }
    return seq;
}

int main() {
    while (true) {
        int num = 0;
        std::cout << "\nEnter a positive number to inspect (or 0 to quit): ";
        if (!(std::cin >> num)) {
            std::cin.clear();
            std::cin.ignore(10000, '\n');
            std::cout << "Please enter a whole number.\n";
            continue;
        }

        if (num == 0) {
            std::cout << "Exiting helper.\n";
            break;
        }

        if (num < 0) {
            std::cout << "Please enter a positive number.\n";
            continue;
        }

        std::cout << "Prime? " << (is_prime(num) ? "Yes" : "No") << "\n";
        std::cout << "Factors: ";
        for (int f : get_factors(num)) {
            std::cout << f << " ";
        }
        std::cout << "\n";

        int second = 0;
        std::cout << "Enter a second number for GCD and LCM (or 0 to skip): ";
        if (std::cin >> second && second > 0) {
            std::cout << "GCD(" << num << ", " << second << ") = " << calc_gcd(num, second) << "\n";
            std::cout << "LCM(" << num << ", " << second << ") = " << calc_lcm(num, second) << "\n";
        } else if (!std::cin) {
            std::cin.clear();
            std::cin.ignore(10000, '\n');
        }

        int seq_step = 0;
        int seq_count = 0;
        std::cout << "Sequence starting at " << num << " - enter step size (or 0 to skip): ";
        if (std::cin >> seq_step && seq_step != 0) {
            std::cout << "How many terms? ";
            if (std::cin >> seq_count && seq_count > 0) {
                std::cout << "Sequence: ";
                for (int val : make_arithmetic_sequence(num, seq_step, seq_count)) {
                    std::cout << val << " ";
                }
                std::cout << "\n";
            } else if (!std::cin) {
                std::cin.clear();
                std::cin.ignore(10000, '\n');
            }
        } else if (!std::cin) {
            std::cin.clear();
            std::cin.ignore(10000, '\n');
        }
    }

    return 0;
}