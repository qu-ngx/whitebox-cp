#include <algorithm>
#include <iostream>
#include <set>
#include <string>
#include <vector>
 
using namespace std;
 
void solve(long long i) {
  while (i >= 0) {
    cout << i << " ";
    if (i == 1)
      return;
 
    if (i % 2 == 0) {
      i = i / 2;
    } else {
      i = i * 3 + 1;
    }
  }
}
 
int main() {
  int n;
  cin >> n;
  solve(n);
  return 0;
}
