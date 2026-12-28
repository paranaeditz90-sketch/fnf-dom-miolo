#pragma header

// Tela do jogo (camGame). Tudo anda em pixel de arte: 1 celula = 8 px do mundo, meia celula = 4 px (o pixel da gosma).
// 3 leituras de textura por pixel, sempre. Sem laco.

uniform vec4 uLuz;    // x,y = de onde vem a luz (mundo), z = forca, w = veu por cima de tudo
uniform vec4 uBorda;  // x = aberracao (meias celulas), y = vinheta, z = grao, w = barras de cinema (fracao da altura)
uniform vec4 uMosh;   // x = forca do datamosh, y = semente, z = canal que escapa (0 azul, 1 verde), w = apagao
uniform vec4 uCam;    // x = seno, y = cosseno da inclinacao, z = 1 / aproximacao, w = quadro do grao
uniform vec2 uCor;    // x = contraste, y = queimado de branco

float acaso(float n)
{
  n = fract(n * 0.1031);
  n *= n + 33.33;
  n *= n + n;
  return fract(n);
}

float acaso2(vec2 p)
{
  vec3 q = fract(vec3(p.xyx) * 0.1031);
  q += dot(q, q.yzx + 33.33);
  return fract((q.x + q.y) * q.z);
}

float meio(vec2 a)
{
  a = floor(a);
  return fract(a.x * 0.5 + a.y * a.y * 0.75);
}

// reticula 4x4 (0..0.94)
float trama(vec2 a)
{
  return meio(a * 0.5) * 0.25 + meio(a);
}

vec4 le(vec2 mundo)
{
  vec2 t = (mundo - uCameraBounds.xy) / (uCameraBounds.zw - uCameraBounds.xy);
  return sampleBitmapScreen(clamp(t, 0.001, 0.999));
}

void main()
{
  vec2 tela = uScreenResolution;
  vec2 janela = uCameraBounds.zw - uCameraBounds.xy;

  // inclinacao da camera feita aqui dentro: nao briga com a camera do jogo
  vec2 q = (screenCoord - 0.5) * tela;
  q = vec2(q.x * uCam.y - q.y * uCam.x, q.x * uCam.x + q.y * uCam.y) * uCam.z;
  vec2 lugar = q / tela + 0.5;
  vec2 mundo = uCameraBounds.xy + lugar * janela;
  vec2 cel = floor(mundo / 8.0);
  vec2 centro = cel * 8.0 + 4.0;
  float d = trama(cel);

  // datamosh: fatias largas escorregam, fatias finas tremem, blocos esticam; um canal de cor fica para tras
  vec2 anda = vec2(0.0);
  vec2 fuga = vec2(0.0);
  if (uMosh.x > 0.0)
  {
    float f = uMosh.x;
    float sem = uMosh.y * 17.0;
    float larga = floor((cel.y + 7.0 * acaso(sem)) / 13.0);
    float fina = floor(cel.y / 3.0);
    vec2 bloco = floor(vec2(cel.x / 16.0, cel.y / 8.0));
    float a = acaso(larga * 3.7 + sem);
    float b = acaso(fina * 5.3 + sem + 91.0);
    float e = acaso2(bloco + sem);
    if (a < f * 0.85) anda.x += floor((acaso(larga + sem * 1.7) - 0.5) * 120.0 * f);
    if (b < f * 0.45) anda.x += floor((acaso(fina + sem * 2.3) - 0.5) * 56.0 * f);
    if (e < f * 0.34) anda += vec2(floor((e / 0.34 - 0.5) * 40.0), floor((acaso2(bloco * 1.7 + sem) - 0.5) * 14.0));
    // esticado: a fatia inteira repete a mesma coluna de pixels
    if (acaso(fina * 1.9 + sem + 40.0) < (f - 0.45) * 0.5) anda.x += floor(cel.x / 24.0) * 24.0 - cel.x;
    fuga.x = floor((acaso(larga * 2.1 + sem + 7.0) - 0.5) * 52.0 * f) + floor(6.0 * f);
    anda *= 8.0;
    fuga *= 8.0;
  }

  // aberracao: anda em degraus de meia celula e so existe nas beiradas da tela
  vec2 fora = (centro - uCameraBounds.xy) / janela - 0.5;
  float raio = dot(fora, fora) * 3.4;
  float ab = floor(uBorda.x * max(0.0, raio - 0.38) + 0.4) * 4.0 * sign(fora.x);

  vec2 aqui = mundo + anda;
  vec2 pr = aqui + vec2(ab, 0.0);
  vec2 pg = aqui + fuga * uMosh.z;
  vec2 pb = aqui - vec2(ab, 0.0) + fuga * (1.0 - uMosh.z);
  vec3 cor = vec3(le(pr).r, le(pg).g, le(pb).b);

  // contraste: esmaga a sombra, segura o claro
  cor = mix(cor, cor * cor * (3.0 - 2.0 * cor), uCor.x);

  // luz quente do lado infectado, em faixas com reticula: so amorna (quem estoura e o clarao atras dele, senao o corpo creme some no branco), nao mexe no preto da gosma e morre antes de chegar no LM
  vec2 vai = (centro + anda - uLuz.xy) * vec2(1.0, 1.3);
  float longe = length(vai) / 1500.0;
  float luz = clamp(uLuz.z * 1.25 - longe * 2.3, 0.0, 1.0);
  luz = floor(luz * 6.0 + d) / 6.0;
  float claro = dot(cor, vec3(0.3, 0.59, 0.11));
  cor += cor * luz * vec3(0.34, 0.12, -0.16) * (0.4 + claro);
  cor += vec3(0.46, 0.17, 0.05) * luz * uLuz.w * clamp(claro * 5.0 - 0.5, 0.0, 1.0);

  // queimado de branco que recua para o lado do Miolo
  float queima = floor(clamp(uCor.y * 1.7 - longe * 1.9, 0.0, 1.0) * 4.0 + d) / 4.0;
  cor = mix(cor, vec3(1.0, 0.97, 0.88), queima);

  // apagao: so sobra o que e muito claro
  cor = mix(cor, max(cor * 1.5 - 0.85, 0.0), uMosh.w);

  // vinheta: so nos cantos, para nao pintar reticula em cima dos personagens
  float v = clamp((abs(fora.x * fora.y) * 4.0 - 0.34) * 1.3 * uBorda.y, 0.0, 0.85);
  cor *= 1.0 - floor(v * 6.0 + d) / 6.0;

  // grao: poucos pixels, tres tons
  float g = acaso2(floor(mundo / 4.0) + uCam.w * 7.0);
  cor += (step(0.93, g) - step(g, 0.07)) * uBorda.z * (0.25 + claro);

  // barras de cinema, com a beirada em reticula
  float beira = min(screenCoord.y, 1.0 - screenCoord.y) * tela.y;
  float barra = (uBorda.w * tela.y - beira) / 24.0;
  cor *= 1.0 - step(0.001, uBorda.w) * step(0.98, barra + trama(floor(screenCoord * tela / 6.0)));

  gl_FragColor = vec4(clamp(cor, 0.0, 1.0), 1.0);
}
