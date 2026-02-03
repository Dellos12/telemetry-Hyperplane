#pragma once

#include "ofMain.h"
#include "ofxOsc.h"

class BinReader : public ofThread {
public:
    float campoSnap[6724]; 
    string ultimoHash = "";
    bool newData = false;

    void threadedFunction() {
        while(isThreadRunning()) {
            string binPath = "../../../models/hiperplano.bin";
            ofFile md5File(binPath + ".md5");
            
            if(md5File.exists()) {
                string hashAtual = ofBufferFromFile(binPath + ".md5").getText();
                
                // Só lê o binário se o hash mudou (integridade confirmada)
                if(hashAtual != ultimoHash) {
                    ofFile file(binPath);
                    ofBuffer buffer = file.readToBuffer();
                    
                    if(buffer.size() == sizeof(campoSnap)) {
                        lock();
                        memcpy(campoSnap, buffer.getData(), sizeof(campoSnap));
                        ultimoHash = hashAtual;
                        newData = true;
                        unlock();
                    }
                }
            }
            ofSleepMillis(20);
        }
    }
};



class ofApp : public ofBaseApp{

	public:
		void setup() override;
		void update() override;
		void draw() override;
		void exit() override;

		

		void keyPressed(int key) override;
		void keyReleased(int key) override;
		void mouseMoved(int x, int y ) override;
		void mouseDragged(int x, int y, int button) override;
		void mousePressed(int x, int y, int button) override;
		void mouseReleased(int x, int y, int button) override;
		void mouseScrolled(int x, int y, float scrollX, float scrollY) override;
		void mouseEntered(int x, int y) override;
		void mouseExited(int x, int y) override;
		void windowResized(int w, int h) override;
		void dragEvent(ofDragInfo dragInfo) override;
		void gotMessage(ofMessage msg) override;

		ofMesh mesh;
    	ofEasyCam cam;
    	BinReader reader; // Instância da nossa Thread
    
    	ofxOscReceiver receiver;
    	ofColor corCampo;
    	float decayReverb = 0.08f; // Controle da suavidade do movimento
    	
		
};
