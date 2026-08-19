module backend_compute_tile #(
    parameter int W = 32,
    parameter int RF_DEPTH = 16,
    parameter int AW = $clog2(RF_DEPTH)
) (
    input  logic             clk,
    input  logic             rst_n,
    input  logic             req_valid,
    input  logic [2:0]       req_op,
    input  logic [W-1:0]     req_a,
    input  logic [W-1:0]     req_b,
    input  logic [AW-1:0]    req_dst,
    output logic             resp_valid,
    output logic [W-1:0]     resp_data
);
    logic [W-1:0] rf [0:RF_DEPTH-1];
    logic [W-1:0] alu_next;
    logic [W-1:0] pipe_data;
    logic [AW-1:0] pipe_dst;
    logic pipe_valid;
    integer i;

    always_comb begin
        unique case (req_op)
            3'd0: alu_next = req_a + req_b;
            3'd1: alu_next = req_a - req_b;
            3'd2: alu_next = req_a ^ req_b;
            3'd3: alu_next = req_a & req_b;
            3'd4: alu_next = req_a | req_b;
            3'd5: alu_next = req_a << req_b[$clog2(W)-1:0];
            3'd6: alu_next = req_a >> req_b[$clog2(W)-1:0];
            default: alu_next = ($signed(req_a) < $signed(req_b)) ? {{W-1{1'b0}},1'b1} : '0;
        endcase
    end

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            pipe_data  <= '0;
            pipe_dst   <= '0;
            pipe_valid <= 1'b0;
            resp_data  <= '0;
            resp_valid <= 1'b0;
            for (i = 0; i < RF_DEPTH; i = i + 1)
                rf[i] <= '0;
        end else begin
            pipe_valid <= req_valid;
            if (req_valid) begin
                pipe_data <= alu_next;
                pipe_dst  <= req_dst;
            end

            resp_valid <= pipe_valid;
            if (pipe_valid) begin
                rf[pipe_dst] <= pipe_data;
                resp_data    <= pipe_data ^ rf[pipe_dst];
            end
        end
    end
endmodule
