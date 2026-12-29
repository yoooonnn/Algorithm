#include <string>
#include <vector>
#include <iostream>
#include <map>

using namespace std;

vector<int> solution(int N, vector<int> stages) {
    vector<int> challenger(N + 2, 0);
    map<int, float> fails(N + 1, (0, 0));
    for (int x : challenger) {
        cout << x << " ";
    }
    cout << endl;
    vector<int> answer;
    return answer;
}