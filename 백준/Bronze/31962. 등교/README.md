# [Bronze IV] 등교 - 31962 

[문제 링크](https://acmicpc.net/problem/31962) 

### 성능 요약

메모리: 96776 KB, 시간: 87 ms, 언어: PyPy3, 점수: 40점

### 분류

사칙연산, 구현, 수학

### 제출 일자

2026년 12월 29일 00:32:20

### 문제 설명

<p>정올이는 수업에 지각하지 않기 위해 학교에 $X$분 이내로 도착해야 한다. 학교로 이동하려면 정류장에 정차하는 $N$개의 버스 중 하나를 선택하여 탑승해야 한다.</p>

<p>게으른 정올이는 최대한 늦게 버스를 타기 위해서 $N$개의 버스의 정보를 찾아보았다. 각 버스가 지금부터 몇 분 후에 정류장에서 출발하며, 정류장에서 출발한 버스가 학교에 도착하기 위해 몇 분이 걸리는지 알아낼 수 있었지만, 어떤 버스를 타고 학교에 갈지 아직 결정하지 못했다.</p>

<p>정올이를 위해서 학교에 지각하지 않는 시각에 도착하는 버스 중에서, 가장 늦게 출발하는 버스가 출발할 때까지 걸리는 시간을 구해주자. 학교에 지각하지 않도록 버스를 선택하는 방법이 없을 수도 있다.</p>

### 입력 

 <p>첫 번째 줄에 $N$과 $X$가 공백을 하나 사이에 두고 주어진다.</p>

<p>두 번째 줄부터 $N$개의 줄에 걸쳐, 한 줄에 하나씩 정류장에서 버스가 출발할 때까지 걸리는 시간 S와, 버스가 정류장에서 학교까지 가는 데 걸리는 시간 $T$가 공백을 하나 사이에 두고 주어진다.</p>

### 출력 

 <p>학교에 $X$분 이내로 도착할 수 없다면, $-1$을 출력한다.</p>

<p>학교에 $X$분 이내로 도착할 수 있다면, 가장 늦게 출발하는 버스가 출발할 때까지 걸리는 시간을 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>10</td><td class="subtask-body"><p>$N = 1$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>15</td><td class="subtask-body"><p>모든 버스는 $X$분 이내로 학교에 도착한다.</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>30</td><td class="subtask-body"><p>모든 버스에 대해 $T = 20$</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>45</td><td class="subtask-body"><p>추가 제약 조건 없음</p>
</td></tr></tbody></table></div>

