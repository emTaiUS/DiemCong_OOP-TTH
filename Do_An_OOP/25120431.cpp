#include <iostream>
#include <string>
#include <iomanip>
#include <sstream>
#include <fstream>
#include <vector>
#include <algorithm>



//Thuộc tính chung lính và tướng đều có :mã, tấn công , phòng thủ , trang bị (có/ko) , sức mạnh
//Thuộc tính riêng của tướng : Kinh Nghiệm - > hệ số tướng
//Các phương thức:tính chỉ số thực chiến 
//Dũng sĩ : V , Cung thủ : A , Hiệp sĩ : K

//Thắng khi Phòng thủ của X > Tấn công của Y và Tấn công của X >= Phòng thủ của Y
//Nếu ko thắng như cách trên thì ai có chỉ số sức mạnh lớn hơn thắng nếu SM bằng nhau thì cả 2 cùng bị loại 
//Sau mỗi trận đánh thì nếu thua thì loại còn thắng thì ở lại và bị trừ p(lính và tướng cũng bị trừ ) vào chỉ số như tấn công và phòng thủ
// buff trang bị và hệ số tướng chỉ buff 1 lần , xếp theo file và tướng ra trận cuối 
// Ai hết quân trước thì thua cả 2 cùng hết ở round cuối thì Hòa DRAW
using namespace std;

//25120431
double v=3,a=2,k=1.5;
double h0=0.5,h1=1,h2=1.5,h3=2.5;
int p=15;

string fmt(double x) {
    ostringstream os;
    os << fixed << setprecision(2) << x;
    return os.str();
}

class Soldier{
    protected:
        string code;
        double attack,defense;
        bool equipped;
        int strength;
    public:
        Soldier(string code ,double attack,double defense,bool equipped,int strength):code(code)
        ,attack(attack),defense(defense),equipped(equipped),strength(strength){}
        virtual ~Soldier() =default;
        string getCode() const {
            return code;
        }
        double getAttack() const {
            return attack;
        }
        double getDefense() const{
            return defense;
        }
        bool isEquipped() const {
            return equipped;
        }
        int getStrength() const {
            return strength;
        }
        virtual string typeCode() const =0;
        virtual double attackFactor() const =0;
        virtual double defenseFactor() const =0;
        
        void applyGeneral(double generalFactor){
            if (equipped){
                attack*=attackFactor();
                defense*=defenseFactor();
            }
            attack*=generalFactor;
            defense*=generalFactor;
        }

        bool beats(const Soldier&other) const{
            return defense>other.attack&&attack>=other.defense;
        }

        void weaken(double p){
            attack-=p;
            defense-=p;
            if(attack<0) attack = 0;
            if(defense<0) defense = 0;
        }

        virtual string toString() const {
            string res="";
            res+=typeCode();
            res+=" "+code;
            res+=" "+fmt(attack);
            res+=" "+fmt(defense);
            if(equipped) res += " YES";
            else res+=" NO";
            res+=" "+to_string(strength);
            return res;
        }
};


class Valiant : public Soldier{
    public:

        Valiant(string code ,double attack,double defense,bool equipped,int strength):Soldier(code,attack,defense,equipped,strength){}
        string typeCode() const {
            return "V";
        }
        double attackFactor() const {
            return 1;
        }
        double defenseFactor() const {
            return v;
        }
};

class Archer : public Soldier{
    public:
        Archer(string code ,double attack,double defense,bool equipped,int strength):Soldier(code,attack,defense,equipped,strength){}
        string typeCode() const {
            return "A";
        }
        double attackFactor() const {
            return a;
        }
        double defenseFactor() const {
            return 1;
        }
};


class Knight : public Soldier{
    public:
        Knight(string code ,double attack,double defense,bool equipped,int strength):Soldier(code,attack,defense,equipped,strength){}

        string typeCode() const {
            return "K";
        }
        double attackFactor() const {
            return k;
        }
        double defenseFactor() const {
            return k;
        }
};

class General : public Soldier{
    private:
        double experience;
    public:
        General(string code,double attack,double defense,bool equipped,int strength,double experience)
        :Soldier(code,attack,defense,equipped,strength),experience(experience){}

        double getExperience() const {
            return experience;
        }

        string typeCode() const {
            return "AG";
        }
        double attackFactor() const {
            return 1;
        }
        double defenseFactor() const {
            return 1;
        }

        double armyFactor() const {
            if(experience==0) return h0;
            else if(experience<=2) return h1;
            else if(experience<=5) return h2;
            else return h3;
        }

        string toString() const {
            return Soldier::toString() + " " + fmt(experience);
        }

};

class Army {
    private:
        string name;
        General* general;
        vector<Soldier*> soldiers;
    public:
        Army() :general(nullptr) {}
        ~Army(){
            delete general;
            for (auto &x : soldiers){
                delete x;
            }
            soldiers.clear();
        }

        string getName() const{
            return name;
        }

        General* getGeneral() const {
            return general;
        }

        const vector<Soldier*>& getSoldiers() const {
            return soldiers;
        }

        int size() const {
            return soldiers.size()+1;
        }

        void read(istream&is){
            string line;
            getline(is,line);
            int n;
            string num;
            for (int i=line.size()-1;i>=0;i--){
                if(line[i]=='\r') {
                    continue;
                }
                if(line[i]==' '){
                    line.erase(i);
                    break;
                }
                num+=line[i];
            }
            name=line;
            reverse(num.begin(),num.end());
            n=stoi(num);

            for (int i=0;i<n;i++){  
                getline(is,line);
                string type,co,temp;
                bool eq=0;
                double at,de;
                int st;
                stringstream ss(line);
                ss >> type >> co >> at >> de >> temp >> st;

                if(temp=="YES") eq=1;
                if(type=="AG"){
                    double ex;
                    ss >> ex;
                    general = new General(co,at,de,eq,st,ex);
                }
                else if(type=="V"){
                    Valiant* Val=new Valiant(co,at,de,eq,st);
                    Val->applyGeneral(general->armyFactor());
                    soldiers.push_back(Val);
                }
                else if(type=="A"){
                    Archer* Ar=new Archer(co,at,de,eq,st);
                    Ar->applyGeneral(general->armyFactor());
                    soldiers.push_back(Ar);
                }
                else {
                    Knight* Kni=new Knight(co,at,de,eq,st);
                    Kni->applyGeneral(general->armyFactor());
                    soldiers.push_back(Kni);
                }
            }   
        }

        void print(ostream&os) const {
            if(general==nullptr) return ;
            int n=soldiers.size()+1;
            os <<name <<' '<<n<<'\n';
            os <<general->toString()<<'\n';
            for (auto x : soldiers){
                os <<x->toString()<<'\n';
            }
        }
};

class Battle{
    private:
        Army* first;
        Army* second;
    public:
        Battle(Army* first,Army* second):first(first),second(second){}
        
        void run(ostream&os){
            os<<"BATTLE\n";
            int cnt=1;
            int n1=first->size();
            int n2=second->size();
            int i=0,j=0;
            while(i<n1&&j<n2){
                os<<"DUEL"<<' '<<cnt;
                Soldier* temp1;
                Soldier* temp2;
                
                if(i<n1-1){
                    temp1=first->getSoldiers()[i];
                }
                else{
                    temp1=first->getGeneral();
                }
                if(j<n2-1){
                    temp2=second->getSoldiers()[j];
                }
                else{
                    temp2=second->getGeneral();
                }

                os<<' '<<temp1->getCode()<<' '<<temp2->getCode();
                if(temp1->beats(*temp2)){
                    os <<' '<<"A";
                    temp1->weaken(p);
                    os<<temp1->getStrength()<<' '<<temp1->getDefense()<<'\n';
                    j++;
                }
                else if(temp2->beats(*temp1)){
                    os <<' '<<"B";
                    temp2->weaken(p);
                    os<<temp2->getStrength()<<' '<<temp2->getDefense()<<'\n';
                    i++;
                }
                else {
                    if(temp1->getStrength()==temp2->getStrength()){
                        os <<' '<<"NONE\n";
                        i++;j++;
                    }
                    else if(temp1->getStrength()>temp2->getStrength()){
                        os <<' '<<"A";
                        temp1->weaken(p);
                        os<<temp1->getStrength()<<' '<<temp1->getDefense()<<'\n';
                        j++;
                    }
                    else {
                        os <<' '<<"B";
                        temp2->weaken(p);
                        os<<temp2->getStrength()<<' '<<temp2->getDefense()<<'\n';
                        i++;
                    }   
                }
                cnt++;
            }
            os<<"RESULT\n";
            if(n1-i>0){
                os<<first->getName()<<" WIN\n";
                os<<first->getGeneral()->toString()<<'\n';
                while(i<n1-1){
                    os<<first->getSoldiers()[i]->toString()<<'\n';
                    i++;
                }
            }
            else if(n2-j>0){
                os<<second->getName()<<" WIN\n";
                os<<second->getGeneral()->toString()<<'\n';
                while(j<n2-1){
                    os<<second->getSoldiers()[j]->toString()<<'\n';
                    j++;
                }
            }
            else {
                os<<"DRAW\n";
            }
        }
};


int main() {
    ifstream fin("input.txt");
    ofstream fout("output.txt");

    Army A, B;
    A.read(fin);
    B.read(fin);

    A.print(fout);
    B.print(fout);

    Battle battle(&A, &B);
    battle.run(fout);

    return 0;
}


