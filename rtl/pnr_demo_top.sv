module pnr_demo_top #(
    parameter int W = 16,
    parameter int DEPTH = 32,
    parameter int AW = $clog2(DEPTH)
) (
    input  logic         clk,
    input  logic         rst_n,
    input  logic         en,
    input  logic [2:0]   op,
    input  logic [W-1:0] a,
    input  logic [W-1:0] b,
    input  logic         mem_we,
    input  logic [AW-1:0] mem_addr,
    input  logic [W-1:0] mem_wdata,
    output logic [W-1:0] result,
    output logic [W-1:0] mem_rdata,
    output logic         valid
);

    logic [W-1:0] alu_y;
    logic [W-1:0] acc_q;
    logic [W-1:0] mem [0:DEPTH-1];
    integer i;

    always_comb begin
        unique case (op)
            3'd0: alu_y = a + b;
            3'd1: alu_y = a - b;
            3'd2: alu_y = a & b;
            3'd3: alu_y = a | b;
            3'd4: alu_y = a ^ b;
            3'd5: alu_y = a << b[$clog2(W)-1:0];
            3'd6: alu_y = a >> b[$clog2(W)-1:0];
            default: alu_y = ($signed(a) < $signed(b)) ? {{W-1{1'b0}},1'b1} : '0;
        endcase
    end

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            acc_q <= '0;
            valid <= 1'b0;
            for (i = 0; i < DEPTH; i = i + 1)
                mem[i] <= '0;
        end else begin
            valid <= 1'b0;
            if (en) begin
                acc_q <= alu_y;
                valid <= 1'b1;
            end
            if (mem_we)
                mem[mem_addr] <= mem_wdata;
        end
    end

    assign result = acc_q;
    assign mem_rdata = mem[mem_addr];

endmodule
