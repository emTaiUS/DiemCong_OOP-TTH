#include <iostream>
#include <vector>
#include <ctime>

using namespace std;

class An{
    An();
    vector<string> pick(vector<string> X){
        vector<string>Y;
        srand(time(nullptr));
        int num=rand()%6;
        for (int i=0;i<=5;i++){
            if(i!=num){
                Y.push_back(X[i]);
            }
        }
    }


};