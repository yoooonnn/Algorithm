#include <iostream>
int main() {
    int n, a[100], t, cnt;
    cnt = 0;
    std::cin >> n;
    for (int i=0; i<n; i++){
        std::cin >> a[i];
    }
    std::cin >> t;
    for (int i=0; i<n; i++){
        if (a[i] == t){
            cnt += 1;
        }
    }
    std::cout << cnt;
    return 0;
}