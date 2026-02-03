#include "ofApp.h"

//--------------------------------------------------------------
void ofApp::setup(){
    ofSetFrameRate(60);
    ofBackground(0);
    
    // Inicializa Grid 82x82
    mesh.setMode(OF_PRIMITIVE_TRIANGLES);
    for(int y = 0; y < 82; y++) {
        for(int x = 0; x < 82; x++) {
            mesh.addVertex(ofVec3f((x-41)*10, (y-41)*10, 0));
            mesh.addColor(ofColor::cyan);
        }
    }
    
    // Conecta os Triângulos
    for(int y=0; y<81; y++) {
        for(int x=0; x<81; x++) {
            int i1 = x + y*82; int i2 = (x+1) + y*82;
            int i3 = x + (y+1)*82; int i4 = (x+1) + (y+1)*82;
            mesh.addIndex(i1); mesh.addIndex(i2); mesh.addIndex(i3);
            mesh.addIndex(i2); mesh.addIndex(i4); mesh.addIndex(i3);
        }
    }
    reader.startThread();
}

//--------------------------------------------------------------
void ofApp::update(){
    reader.lock();
    for(int i=0; i<mesh.getNumVertices(); i++) {
        float alvoZ = (reader.campoSnap[i] - 0.5f) * 250.0f;
        float currentZ = mesh.getVertex(i).z;
        // O Reverb numérico agora viaja entre estados 100% íntegros
        mesh.setVertex(i, ofVec3f(mesh.getVertex(i).x, mesh.getVertex(i).y, ofLerp(currentZ, alvoZ, 0.07)));
        mesh.setColor(i, ofColor::fromHsb(ofMap(alvoZ, -50, 50, 130, 180), 200, 255));
    }
    reader.unlock(); 
    
}


//--------------------------------------------------------------
void ofApp::draw(){
   ofEnableDepthTest();
    cam.begin();

    // --- CONFIGURAÇÃO DE LINHAS PURAS ---
    ofNoFill();             // Garante que nada tenha preenchimento
    ofSetLineWidth(1);      // Linhas finas para precisão didática
    
    // 1. GRADE DE COORDENADAS (ofDrawGrid)
    // Cores discretas para não ofuscar o campo principal
    ofSetColor(100, 100, 100, 180); 
    
    // ofDrawGrid(tamanho_passo, numero_passos, labels, x, y, z)
    // Ativamos apenas as linhas puras nos eixos X e Y
    ofDrawGrid(50.0f, 20, true, true, true, false);

    // 2. EIXOS DE ROTAÇÃO (Linhas puras centrais)
    ofSetLineWidth(2);
    ofDrawAxis(150); // Linhas sólidas X(R), Y(G), Z(B) no centro

    // 3. O HIPERPLANO (LINHAS PURAS)
    ofSetColor(255);
    ofSetLineWidth(1.2);
    // drawWireframe desenha apenas as conexões, sem faces
    mesh.drawWireframe();

    cam.end();
    ofDisableDepthTest();

    // HUD Minimalista
    ofSetColor(200);
    ofDrawBitmapString("MODO: LINHAS PURAS | SNAPSHOT: ATIVO", 20, 20);
   
    
}


//--------------------------------------------------------------
void ofApp::exit(){
    reader.stopThread();
}

//--------------------------------------------------------------
void ofApp::keyPressed(int key){

}

//--------------------------------------------------------------
void ofApp::keyReleased(int key){

}

//--------------------------------------------------------------
void ofApp::mouseMoved(int x, int y ){

}

//--------------------------------------------------------------
void ofApp::mouseDragged(int x, int y, int button){

}

//--------------------------------------------------------------
void ofApp::mousePressed(int x, int y, int button){

}

//--------------------------------------------------------------
void ofApp::mouseReleased(int x, int y, int button){

}

//--------------------------------------------------------------
void ofApp::mouseScrolled(int x, int y, float scrollX, float scrollY){

}

//--------------------------------------------------------------
void ofApp::mouseEntered(int x, int y){

}

//--------------------------------------------------------------
void ofApp::mouseExited(int x, int y){

}

//--------------------------------------------------------------
void ofApp::windowResized(int w, int h){

}

//--------------------------------------------------------------
void ofApp::gotMessage(ofMessage msg){

}

//--------------------------------------------------------------
void ofApp::dragEvent(ofDragInfo dragInfo){ 

}
