
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

def printin(n):
    if n == 0:
        return
    printin(n-1)
    print(n)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def largest(arr, n):
    if n == 1:
        return arr[0]
    return max(arr[n - 1], largest(arr, n - 1))


def countdigits(n):
    if n == 0:
        return 0
    return 1 + countdigits(n // 10)


def sumdigits(n):
    if n == 0:
        return 0
    return (n % 10) + sumdigits(n // 10)


def issorted(arr, n):
    if n <= 1:
        return True
    if arr[n - 1] < arr[n - 2]:
        return False
    return issorted(arr, n - 1)


def ispalindromenum(n, original=None):
    if original is None:
        original = n

    def reverse(n, rev=0):
        if n == 0:
            return rev
        return reverse(n // 10, rev * 10 + n % 10)

    return original == reverse(n)

def sumarr(arr, i=0):
    if i == len(arr):
        return 0
    return arr[0] + sumarr(arr, i + 1)

def ispalindromearr(arr, left, right):
    if left >= right:
        return True
    if arr[left] != arr[right]:
        return False
    return ispalindromearr(arr, left + 1, right - 1)


def isprime(n, i=2):
    if n <= 1:
        return False
    if i * i > n:
        return True
    if n % i == 0:
        return False
    return isprime(n, i + 1)

while True:
        a = 2
        b = 4
        arr = [2, 5, 6, 7, 9]
        n = 5

        print("GCD:", gcd(a, b))

        print("\nNUMBER")
        print("Factorial:", factorial(n))
        print("Number of Digits:", countdigits(n))
        print("Sum of Digits:", sumdigits(n))
        print("Palindrome Number:", ispalindromenum(n))
        print("Prime:", isprime(n))

        print("\nARRAY")
        print("Sum of Array: ", sumarr(arr, i = 0))
        print("Largest:", largest(arr, len(arr)))
        print("Sorted:", issorted(arr, len(arr)))
        print("Palindrome Array:", ispalindromearr(arr, 0, len(arr) - 1))

        break