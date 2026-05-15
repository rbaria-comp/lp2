import java.util.*;

class Graph {

	int n;
	List<List<Integer>> adj;

	Graph(int n) {
		this.n = n;
		adj = new ArrayList<>();

		for(int i = 0;i<n;i++) {
			adj.add(new ArrayList<>());
		}
	}

	void addEdge(int u,int v) {

		adj.get(u).add(v);
		adj.get(v).add(u);
	}

	void bfstraversal(int start) {
		boolean[] visited = new boolean[n];
		Queue<Integer> q = new LinkedList<>();

		q.add(start);
		visited[start] = true;

		while(!q.isEmpty()) {
			int node = q.poll();
			System.out.print(node+"   ");

			for(int neighbour:adj.get(node)) {
				if(!visited[neighbour]){
					visited[neighbour] = true;
					q.add(neighbour);
				}
			}
		}
	}

	void dfstraversal(int start, boolean[] visited) {
		
		visited[start] = true;
		System.out.print(start + "   ");
		
		for(int neighbour:adj.get(start)) {
			if(!visited[neighbour]) {
				dfstraversal(neighbour,visited);
			}
		}
	}

	void printGraph() {
		for(int i = 0;i< n ;i++) {
			System.out.print(i+" --> ");
			for(int neighbour : adj.get(i)) {
				System.out.print(neighbour+"   ");
			}
			System.out.println();
		}
	}
}


class Main {

	public static void main(String[] args) {

		Graph g = new Graph(5);
		g.addEdge(0,1);
		g.addEdge(0,2);
		g.addEdge(1,3);
		g.addEdge(2,4);
		g.addEdge(2,3);
		
		g.printGraph();
		g.bfstraversal(0);

		boolean[] visited = new boolean[5];
		g.dfstraversal(0,visited);
	}


}

